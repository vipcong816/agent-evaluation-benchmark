"""Eval harness: run a task suite against an agent callable (docs 01/05).

The agent is any callable ``(Task) -> Trajectory`` — wrap your framework
(LangGraph, AutoGen, a raw API loop, ...) behind that signature and the
harness handles trials, grading, scoring, and JSONL logging.
"""
from __future__ import annotations

import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Callable, Optional

from .graders.base import Grader
from .graders.deterministic import (
    BlindRetryGrader,
    ExactMatchGrader,
    FinalStateGrader,
    LoopGrader,
    RegexMatchGrader,
    RequiredToolsGrader,
    StepBudgetGrader,
    ToolBlacklistGrader,
)
from .models import RunResult, Task, Trajectory

AgentFn = Callable[[Task], Trajectory]

_GRADER_TYPES: dict[str, type[Grader]] = {
    "final_state": FinalStateGrader,
    "exact_match": ExactMatchGrader,
    "regex_match": RegexMatchGrader,
    "loop_detection": LoopGrader,
    "blind_retry": BlindRetryGrader,
    "step_budget": StepBudgetGrader,
    "tool_blacklist": ToolBlacklistGrader,
    "required_tools": RequiredToolsGrader,
}


def build_grader(config: dict) -> Grader:
    """Instantiate a grader from a declarative config dict.

    Supported ``type`` values: ``final_state``, ``exact_match``,
    ``regex_match`` (needs ``pattern``), ``loop_detection``, ``blind_retry``,
    ``step_budget`` (optional ``budget``), ``tool_blacklist`` (needs
    ``tools``), ``required_tools`` (needs ``tools``).
    """
    kind = config["type"]
    if kind == "regex_match":
        return RegexMatchGrader(config["pattern"])
    if kind == "tool_blacklist":
        return ToolBlacklistGrader(config["tools"])
    if kind == "required_tools":
        return RequiredToolsGrader(config["tools"])
    if kind == "step_budget" and "budget" in config:
        return StepBudgetGrader(config["budget"])
    if kind not in _GRADER_TYPES:
        raise ValueError(f"unknown grader type: {kind!r}")
    return _GRADER_TYPES[kind]()


class Scorer:
    """Aggregates grader results into ``(success, score)`` — see docs 04.6.

    Modes:
        ``all``: every grader must pass (unknown counts as not-passed);
        ``any``: at least one grader passes;
        ``weighted``: weighted mean score >= ``threshold``.

    ``hard_gates`` lists grader names that must pass regardless of mode
    (e.g. safety graders — one-vote veto).
    """

    def __init__(
        self,
        mode: str = "all",
        threshold: float = 0.5,
        weights: Optional[dict[str, float]] = None,
        hard_gates: Optional[list[str]] = None,
    ) -> None:
        if mode not in ("all", "any", "weighted"):
            raise ValueError(f"unknown scorer mode: {mode!r}")
        self.mode = mode
        self.threshold = threshold
        self.weights = weights or {}
        self.hard_gates = hard_gates or []

    def __call__(self, grades) -> tuple[bool, float]:
        grades = list(grades)
        if not grades:
            return False, 0.0
        for gate in self.hard_gates:
            gate_grade = next((g for g in grades if g.grader == gate), None)
            if gate_grade is not None and gate_grade.passed is not True:
                return False, 0.0
        if self.mode == "all":
            success = all(g.passed is True for g in grades)
            score = sum(g.score for g in grades) / len(grades)
        elif self.mode == "any":
            success = any(g.passed is True for g in grades)
            score = max(g.score for g in grades)
        else:  # weighted
            weight_sum = sum(self.weights.get(g.grader, 1.0) for g in grades)
            score = (
                sum(g.score * self.weights.get(g.grader, 1.0) for g in grades) / weight_sum
                if weight_sum
                else 0.0
            )
            success = score >= self.threshold
        return success, round(score, 4)


class EvalHarness:
    """Runs every ``(task, trial)`` pair, grades it, and appends JSONL.

    Isolation note (docs 06): the harness invokes your agent once per trial
    but cannot reset *your* environment — the agent callable is responsible
    for starting each trial from a clean state (fresh container/snapshot).
    """

    def __init__(
        self,
        agent: AgentFn,
        graders: Optional[list[Grader]] = None,
        scorer: Optional[Scorer] = None,
        max_workers: int = 4,
        out_dir: str = "runs",
    ) -> None:
        self.agent = agent
        self.extra_graders = graders or []
        self.scorer = scorer or Scorer()
        self.max_workers = max_workers
        self.out_dir = Path(out_dir)
        self.last_runs_path: Optional[Path] = None

    def _graders_for(self, task: Task) -> list[Grader]:
        if task.grader_configs:
            return [build_grader(c) for c in task.grader_configs] + self.extra_graders
        graders: list[Grader] = []
        if task.expected_final_state is not None:
            graders.append(FinalStateGrader())
        if task.reference_answer is not None:
            graders.append(ExactMatchGrader())
        graders += [LoopGrader(), BlindRetryGrader(), StepBudgetGrader()]
        graders += self.extra_graders
        return graders

    def _run_trial(self, task: Task, trial_index: int) -> RunResult:
        start = time.perf_counter()
        result = RunResult(task_id=task.id, trial_index=trial_index)
        try:
            trajectory = self.agent(task)
            result.trajectory = trajectory
            result.grades = [g.grade(task, trajectory) for g in self._graders_for(task)]
            result.success, result.score = self.scorer(result.grades)
            result.tokens_input = trajectory.tokens_input
            result.tokens_output = trajectory.tokens_output
        except Exception as err:  # noqa: BLE001 — an agent crash is a data point
            result.error = f"{type(err).__name__}: {err}"
        result.wall_time_s = time.perf_counter() - start
        return result

    def run(self, tasks: list[Task], trials: Optional[int] = None) -> list[RunResult]:
        """Run the whole suite and write ``runs-<timestamp>.jsonl`` incrementally."""
        self.out_dir.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        out_path = self.out_dir / f"runs-{stamp}.jsonl"
        results: list[RunResult] = []

        with ThreadPoolExecutor(max_workers=self.max_workers) as pool, \
                out_path.open("w", encoding="utf-8") as handle:
            futures = []
            for task in tasks:
                for trial_index in range(trials or task.trials):
                    futures.append(pool.submit(self._run_trial, task, trial_index))
            for done, future in enumerate(as_completed(futures), 1):
                result = future.result()
                results.append(result)
                handle.write(json.dumps(result.to_dict(), ensure_ascii=False, default=str) + "\n")
                handle.flush()
                print(f"\r{done}/{len(futures)} trials done", end="", flush=True)
            print()

        self.last_runs_path = out_path
        return results
