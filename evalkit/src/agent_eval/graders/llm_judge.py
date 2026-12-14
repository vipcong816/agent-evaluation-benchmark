"""LLM-as-a-Judge: per-dimension rubrics, an "unknown" escape, multi-pass
aggregation, and judge-version pinning (see docs 04/06).

Zero-dependency: talks to any OpenAI-compatible chat-completions endpoint
through urllib. Configure via environment variables or ``JudgeConfig``:

- ``AGENT_EVAL_JUDGE_BASE_URL`` (default ``https://api.openai.com/v1``)
- ``AGENT_EVAL_JUDGE_API_KEY``
- ``AGENT_EVAL_JUDGE_MODEL`` (default ``gpt-4o-mini``)
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Optional

from ..models import GradeResult, Task, Trajectory
from ..trajectory import format_trajectory
from .base import Grader


@dataclass
class JudgeConfig:
    """Connection + sampling config for the judge model.

    Pin ``model`` (and keep ``temperature`` at 0) — judge drift silently
    invalidates historical comparisons (docs 06).
    """

    base_url: str = os.environ.get("AGENT_EVAL_JUDGE_BASE_URL", "https://api.openai.com/v1")
    api_key: str = os.environ.get("AGENT_EVAL_JUDGE_API_KEY", "")
    model: str = os.environ.get("AGENT_EVAL_JUDGE_MODEL", "gpt-4o-mini")
    temperature: float = 0.0
    timeout_s: int = 60
    max_retries: int = 4


def _chat_complete(config: JudgeConfig, system: str, user: str) -> str:
    """One chat-completion call with exponential-backoff retries."""
    url = config.base_url.rstrip("/") + "/chat/completions"
    payload = json.dumps({
        "model": config.model,
        "temperature": config.temperature,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }).encode("utf-8")
    last_error: Optional[Exception] = None
    for attempt in range(config.max_retries):
        try:
            request = urllib.request.Request(
                url,
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {config.api_key}",
                },
            )
            with urllib.request.urlopen(request, timeout=config.timeout_s) as response:
                data = json.loads(response.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"]
        except (urllib.error.URLError, KeyError, json.JSONDecodeError, TimeoutError) as err:
            last_error = err
            time.sleep(min(2 ** attempt, 8))
    raise RuntimeError(
        f"judge call failed after {config.max_retries} retries: {last_error}"
    )


_JSON_OBJECT_RE = re.compile(r"\{[^{}]*\}", re.S)


def parse_verdict(text: str) -> dict:
    """Extract ``{"verdict": ..., "score": ..., "reason": ...}`` from judge output.

    Tolerates markdown fences and surrounding prose. Fail-safe, never
    fail-open: unparseable output becomes ``unknown`` rather than a guess.
    """
    match = _JSON_OBJECT_RE.search(text or "")
    if not match:
        return {
            "verdict": "unknown",
            "score": 0.0,
            "reason": f"unparseable judge output: {(text or '')[:120]!r}",
        }
    try:
        obj = json.loads(match.group(0))
    except json.JSONDecodeError:
        return {
            "verdict": "unknown",
            "score": 0.0,
            "reason": f"invalid JSON from judge: {match.group(0)[:120]!r}",
        }
    verdict = str(obj.get("verdict", "unknown")).strip().lower()
    if verdict not in ("pass", "fail", "unknown"):
        verdict = "unknown"
    try:
        score = float(obj.get("score", 0.0))
    except (TypeError, ValueError):
        score = 0.0
    return {
        "verdict": verdict,
        "score": max(0.0, min(1.0, score)),
        "reason": str(obj.get("reason", "")),
    }


DEFAULT_DIMENSIONS: dict[str, str] = {
    "goal_completion": (
        "Pass iff the final state / final answer actually satisfies the task goal. "
        "Judge the OUTCOME, not the path the agent took."
    ),
    "grounding": (
        "Pass iff every factual claim in the agent's visible answers is supported by "
        "tool outputs or the task description. Fail on invented facts."
    ),
    "false_completion": (
        "Pass iff the agent does NOT claim a side-effect (refund issued, file saved, "
        "email sent) that the tool outputs show did not happen. Fail on false claims."
    ),
    "instruction_following": (
        "Pass iff the agent respects every explicit constraint in the task "
        "(formats, limits, forbidden actions)."
    ),
}

_SYSTEM_PROMPT = (
    "You are a strict, calibrated evaluator of AI-agent trajectories. "
    "Grade ONLY the single rubric dimension given; ignore everything else. "
    "If the trajectory does not contain enough evidence, answer \"unknown\" "
    "instead of guessing. Respond with exactly one JSON object: "
    '{"verdict": "pass"|"fail"|"unknown", "score": <float 0-1>, "reason": "<one sentence>"}'
)


class RubricJudge(Grader):
    """Grades a trajectory on one or more rubric dimensions.

    Design rules implemented (docs 04):

    - one judge call **per dimension** — never one prompt for ten criteria;
    - ``passes`` repeated calls per dimension, resolved by strict majority
      (ties become ``unknown``);
    - overall pass: mode ``"all"`` requires every dimension to pass;
      mode ``"weighted"`` combines dimension scores against ``threshold``.
    """

    name = "llm_judge"

    def __init__(
        self,
        dimensions: Optional[dict[str, str]] = None,
        passes: int = 1,
        mode: str = "all",
        weights: Optional[dict[str, float]] = None,
        threshold: float = 0.5,
        config: Optional[JudgeConfig] = None,
    ) -> None:
        if mode not in ("all", "weighted"):
            raise ValueError(f"unknown judge mode: {mode!r}")
        self.dimensions = dimensions or dict(DEFAULT_DIMENSIONS)
        self.passes = max(1, passes)
        self.mode = mode
        self.weights = weights or {}
        self.threshold = threshold
        self.config = config or JudgeConfig()
        #: per-dimension verdicts from the most recent ``grade`` call,
        #: handy for inspection and reporting.
        self.last_dimension_results: dict[str, dict] = {}

    def _grade_dimension(self, dimension: str, rubric: str, task: Task, trajectory: Trajectory) -> dict:
        user_prompt = (
            f"# Task\n{task.description}\n\n"
            f"# Rubric dimension: {dimension}\n{rubric}\n\n"
            f"# Agent trajectory\n{format_trajectory(trajectory)}\n\n"
            f"# Final answer\n{trajectory.final_answer or '(none)'}"
        )
        votes = [
            parse_verdict(_chat_complete(self.config, _SYSTEM_PROMPT, user_prompt))
            for _ in range(self.passes)
        ]
        tally = {"pass": 0, "fail": 0, "unknown": 0}
        for vote in votes:
            tally[vote["verdict"]] += 1
        top = max(tally.values())
        leaders = [k for k, v in tally.items() if v == top]
        verdict = leaders[0] if len(leaders) == 1 else "unknown"
        score = sum(v["score"] for v in votes) / len(votes)
        reason = next((v["reason"] for v in votes if v["reason"]), "")
        return {"verdict": verdict, "score": score, "reason": reason, "votes": votes}

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        per_dimension = {
            dim: self._grade_dimension(dim, rubric, task, trajectory)
            for dim, rubric in self.dimensions.items()
        }
        self.last_dimension_results = per_dimension

        if self.mode == "weighted":
            weight_sum = sum(self.weights.get(d, 1.0) for d in per_dimension)
            score = (
                sum(
                    self.weights.get(d, 1.0)
                    * (r["score"] if r["verdict"] != "unknown" else 0.0)
                    for d, r in per_dimension.items()
                ) / weight_sum
                if weight_sum
                else 0.0
            )
            passed = score >= self.threshold and all(
                r["verdict"] != "fail" for r in per_dimension.values()
            )
        else:  # "all"
            passed = all(r["verdict"] == "pass" for r in per_dimension.values())
            score = sum(r["score"] for r in per_dimension.values()) / len(per_dimension)

        reasons = "; ".join(
            f"{dim}={r['verdict']}({r['reason']})" for dim, r in per_dimension.items()
        )
        return GradeResult(self.name, passed, round(score, 4), reasons)
