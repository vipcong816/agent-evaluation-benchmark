"""Reliability statistics: pass@k, pass^k, confidence intervals, cost.

See docs 02 for why single-run scores are meaningless for non-deterministic
agents, and docs 06 for the confidence-interval requirement.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import comb
from typing import Optional

from .models import RunResult


def pass_at_k(n: int, c: int, k: int) -> float:
    """Unbiased pass@k estimator.

    Probability that at least one of ``k`` runs succeeds, estimated from
    ``n`` independent runs of which ``c`` succeeded:
    ``1 - C(n-c, k) / C(n, k)``.
    """
    if n <= 0 or not 0 < k <= n or not 0 <= c <= n:
        raise ValueError(f"invalid inputs: n={n}, c={c}, k={k}")
    if n - c < k:
        return 1.0
    return 1.0 - comb(n - c, k) / comb(n, k)


def pass_caret_k(n: int, c: int, k: int) -> float:
    """pass^k (τ-bench): probability that ALL ``k`` runs succeed.

    Estimated from ``n`` independent runs of which ``c`` succeeded:
    ``C(c, k) / C(n, k)``; 0 when ``c < k``.
    """
    if n <= 0 or not 0 < k <= n or not 0 <= c <= n:
        raise ValueError(f"invalid inputs: n={n}, c={c}, k={k}")
    if c < k:
        return 0.0
    return comb(c, k) / comb(n, k)


def wilson_ci(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion (95% by default).

    Preferred over the normal approximation for small ``n`` — agent evals
    routinely run only 4–10 trials per task.
    """
    if n <= 0:
        return (0.0, 1.0)
    p = successes / n
    denominator = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denominator
    margin = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / denominator
    return (max(0.0, center - margin), min(1.0, center + margin))


@dataclass
class TaskStats:
    """Aggregated statistics for one task across its trials."""

    task_id: str
    trials: int
    successes: int
    pass_at_1: float
    ci_low: float
    ci_high: float
    mean_score: float
    pass_caret_k: Optional[float] = None
    avg_tokens: float = 0.0
    avg_wall_time_s: float = 0.0
    avg_steps: float = 0.0
    errors: int = 0


def summarize(results: list[RunResult], k: int = 4) -> list[TaskStats]:
    """Group run results by task and compute per-task statistics.

    ``k`` controls the pass^k column; pass^k is reported when the task has
    at least ``k`` trials, otherwise ``None``.
    """
    by_task: dict[str, list[RunResult]] = {}
    for result in results:
        by_task.setdefault(result.task_id, []).append(result)

    stats: list[TaskStats] = []
    for task_id, runs in by_task.items():
        n = len(runs)
        c = sum(1 for r in runs if r.success)
        ci_low, ci_high = wilson_ci(c, n)
        valid = [r for r in runs if r.error is None]
        stats.append(TaskStats(
            task_id=task_id,
            trials=n,
            successes=c,
            pass_at_1=c / n,
            ci_low=ci_low,
            ci_high=ci_high,
            mean_score=sum(r.score for r in runs) / n,
            pass_caret_k=pass_caret_k(n, c, min(k, n)) if n >= 2 else None,
            avg_tokens=sum(r.tokens_input + r.tokens_output for r in valid) / max(len(valid), 1),
            avg_wall_time_s=sum(r.wall_time_s for r in valid) / max(len(valid), 1),
            avg_steps=sum(r.trajectory.step_count for r in valid) / max(len(valid), 1),
            errors=sum(1 for r in runs if r.error is not None),
        ))
    return stats


def overall(results: list[RunResult]) -> dict:
    """Fleet-wide totals: success share, tokens, wall time, error count."""
    n = len(results)
    if n == 0:
        return {"trials": 0}
    return {
        "trials": n,
        "successes": sum(1 for r in results if r.success),
        "success_rate": sum(1 for r in results if r.success) / n,
        "total_tokens": sum(r.tokens_input + r.tokens_output for r in results),
        "total_wall_time_s": sum(r.wall_time_s for r in results),
        "errors": sum(1 for r in results if r.error is not None),
    }
