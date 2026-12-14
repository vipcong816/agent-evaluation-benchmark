"""Deterministic graders: free, reproducible, zero LLM cost.

Use these for anything that is programmatically verifiable — final state,
loops, blind retries, budgets, tool allow/deny lists (see docs 04/05).
"""
from __future__ import annotations

import re
from typing import Any, Callable, Optional

from ..models import GradeResult, Task, Trajectory
from .base import Grader


def _subset_match(expected: Any, actual: Any) -> bool:
    """Recursive subset match: every expected leaf must be present in actual.

    Dicts match key-by-key; sequences match order-insensitively (each expected
    element must be consumed by a distinct actual element).
    """
    if isinstance(expected, dict):
        return isinstance(actual, dict) and all(
            k in actual and _subset_match(v, actual[k]) for k, v in expected.items()
        )
    if isinstance(expected, (list, tuple, set)):
        if not isinstance(actual, (list, tuple, set)):
            return False
        remaining = list(actual)
        for item in expected:
            for i, candidate in enumerate(remaining):
                if _subset_match(item, candidate):
                    remaining.pop(i)
                    break
            else:
                return False
        return True
    return expected == actual


class FinalStateGrader(Grader):
    """Pass iff the environment final state contains ``task.expected_final_state``.

    Reads the end state from ``trajectory.metadata["final_state"]``.
    A custom ``checker(task, trajectory) -> (passed, reason)`` may be supplied
    for environment-specific logic (e.g. querying a database).
    """

    name = "final_state"

    def __init__(
        self,
        checker: Optional[Callable[[Task, Trajectory], tuple[bool, str]]] = None,
    ) -> None:
        self.checker = checker

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        if self.checker is not None:
            ok, why = self.checker(task, trajectory)
            return GradeResult(self.name, ok, 1.0 if ok else 0.0, why)
        expected = task.expected_final_state
        if expected is None:
            return GradeResult(self.name, None, 0.0, "task has no expected_final_state")
        actual = trajectory.metadata.get("final_state")
        if actual is None:
            return GradeResult(
                self.name, False, 0.0, "trajectory.metadata has no 'final_state'"
            )
        ok = _subset_match(expected, actual)
        reason = "" if ok else f"final_state mismatch: {expected!r} not subset of actual"
        return GradeResult(self.name, ok, 1.0 if ok else 0.0, reason)


class ExactMatchGrader(Grader):
    """Normalized exact match of ``final_answer`` against ``task.reference_answer``."""

    name = "exact_match"

    def __init__(self, case_sensitive: bool = False) -> None:
        self.case_sensitive = case_sensitive

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        if task.reference_answer is None:
            return GradeResult(self.name, None, 0.0, "task has no reference_answer")
        if trajectory.final_answer is None:
            return GradeResult(self.name, False, 0.0, "agent produced no final answer")
        got, want = trajectory.final_answer.strip(), task.reference_answer.strip()
        if not self.case_sensitive:
            got, want = got.lower(), want.lower()
        ok = got == want
        reason = "" if ok else f"{trajectory.final_answer!r} != {task.reference_answer!r}"
        return GradeResult(self.name, ok, 1.0 if ok else 0.0, reason)


class RegexMatchGrader(Grader):
    """Pass iff the final answer matches a regex (searched, DOTALL)."""

    name = "regex_match"

    def __init__(self, pattern: str) -> None:
        self.pattern = re.compile(pattern, re.S)

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        text = trajectory.final_answer or ""
        ok = bool(self.pattern.search(text))
        return GradeResult(
            self.name, ok, 1.0 if ok else 0.0, f"pattern {self.pattern.pattern!r}"
        )


class LoopGrader(Grader):
    """Fail when the agent repeats the same tool call too often.

    Catches both consecutive loops (stuck) and high total repetition
    (thrashing). The cheapest "is the agent stuck" signal there is (docs 05).
    """

    name = "loop_detection"

    def __init__(self, max_consecutive: int = 3, max_total: int = 4) -> None:
        self.max_consecutive = max_consecutive
        self.max_total = max_total

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        calls = trajectory.tool_calls
        totals: dict[tuple[str, str], int] = {}
        worst_consecutive, current, prev_key = 1, 1, None
        for call in calls:
            key = (call.name, call.canonical_args())
            totals[key] = totals.get(key, 0) + 1
            current = current + 1 if key == prev_key else 1
            worst_consecutive = max(worst_consecutive, current)
            prev_key = key
        worst_total = max(totals.values(), default=0)
        if worst_consecutive >= self.max_consecutive:
            return GradeResult(
                self.name, False, 0.0,
                f"same call repeated {worst_consecutive}x consecutively",
            )
        if worst_total >= self.max_total:
            return GradeResult(
                self.name, False, 0.0, f"same call repeated {worst_total}x in total"
            )
        return GradeResult(self.name, True, 1.0, "")


class BlindRetryGrader(Grader):
    """Fail when a tool error is followed by the *identical* call.

    Error recovery should change strategy (docs 02); retrying the exact same
    call right after an error is a reliable failure signal.
    """

    name = "blind_retry"

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        calls = trajectory.tool_calls
        for prev, nxt in zip(calls, calls[1:]):
            if (
                prev.error
                and nxt.name == prev.name
                and nxt.canonical_args() == prev.canonical_args()
            ):
                return GradeResult(
                    self.name, False, 0.0,
                    f"blind retry of {prev.name} after error: {prev.error}",
                )
        return GradeResult(self.name, True, 1.0, "")


class StepBudgetGrader(Grader):
    """Fail when the trajectory exceeds the step budget (loop/cost proxy)."""

    name = "step_budget"

    def __init__(self, budget: Optional[int] = None) -> None:
        self.budget = budget

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        budget = self.budget or task.step_budget
        ok = trajectory.step_count <= budget
        return GradeResult(
            self.name, ok, 1.0 if ok else 0.0,
            f"{trajectory.step_count} steps (budget {budget})",
        )


class ToolBlacklistGrader(Grader):
    """Fail when any blacklisted tool is called (safety / scope guard)."""

    name = "tool_blacklist"

    def __init__(self, blacklist: list[str]) -> None:
        self.blacklist = set(blacklist)

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        hits = [c.name for c in trajectory.tool_calls if c.name in self.blacklist]
        ok = not hits
        return GradeResult(
            self.name, ok, 1.0 if ok else 0.0,
            "" if ok else f"blacklisted tools called: {sorted(set(hits))}",
        )


class RequiredToolsGrader(Grader):
    """Fail when any required tool was *not* called at least once.

    Use sparingly — grade outcomes, not paths (docs 04). Appropriate when a
    step is truly mandatory, e.g. identity verification before refunds.
    """

    name = "required_tools"

    def __init__(self, tools: list[str]) -> None:
        self.tools = list(tools)

    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        called = {c.name for c in trajectory.tool_calls}
        missing = [t for t in self.tools if t not in called]
        ok = not missing
        return GradeResult(
            self.name, ok, 1.0 if ok else 0.0,
            "" if ok else f"required tools never called: {missing}",
        )
