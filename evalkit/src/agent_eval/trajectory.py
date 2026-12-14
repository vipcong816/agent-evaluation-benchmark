"""Trajectory-level helpers: default code checks + judge serialization."""
from __future__ import annotations

from .graders.deterministic import BlindRetryGrader, LoopGrader, StepBudgetGrader
from .models import GradeResult, Task, Trajectory


def run_code_checks(task: Task, trajectory: Trajectory, checks=None) -> list[GradeResult]:
    """Default rule-based trajectory checks: loops, blind retries, step budget.

    These run at zero LLM cost — wire them into every eval (docs 05).
    """
    checks = checks or [LoopGrader(), BlindRetryGrader(), StepBudgetGrader()]
    return [check.grade(task, trajectory) for check in checks]


def format_trajectory(trajectory: Trajectory, max_chars: int = 8000) -> str:
    """Compact step-by-step serialization for judge prompts."""
    lines: list[str] = []
    for index, step in enumerate(trajectory.steps, 1):
        parts = [f"[{index}]"]
        if step.thought:
            parts.append(f"thought: {step.thought}")
        if step.action:
            parts.append(f"tool: {step.action.name}({step.action.canonical_args()})")
            if step.action.error:
                parts.append(f"error: {step.action.error}")
            elif step.action.result is not None:
                parts.append(f"result: {str(step.action.result)[:500]}")
        if step.observation:
            parts.append(f"observation: {step.observation[:500]}")
        if step.output_text:
            parts.append(f"say: {step.output_text[:500]}")
        lines.append(" | ".join(parts))
    text = "\n".join(lines)
    if len(text) > max_chars:
        text = text[:max_chars] + f"\n... [truncated {len(text) - max_chars} chars]"
    return text
