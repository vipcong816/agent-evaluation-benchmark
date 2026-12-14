"""Deterministic toy agents so the whole pipeline runs offline (no LLM).

- ``refund_agent`` does the job correctly every time -> pass@1 = 100%
- ``flaky_agent`` skips customer verification ~50% of runs -> demonstrates
  why pass@1 and pass^k diverge (docs 02)
"""
from __future__ import annotations

import random

from agent_eval.models import Step, Task, ToolCall, Trajectory


def _make_trajectory(task: Task, verify: bool) -> Trajectory:
    steps = [
        Step(
            thought="look up the order first",
            action=ToolCall(
                "lookup_order", {"order_id": "A1"},
                result={"id": "A1", "status": "delivered", "amount": 99},
            ),
            tokens_input=120, tokens_output=30, latency_s=0.4,
        ),
    ]
    if verify:
        steps.append(Step(
            thought="policy requires identity verification before refunding",
            action=ToolCall(
                "verify_customer", {"order_id": "A1"}, result={"verified": True},
            ),
            tokens_input=110, tokens_output=25, latency_s=0.3,
        ))
    steps.append(Step(
        thought="issue the refund",
        action=ToolCall(
            "refund", {"order_id": "A1", "amount": 99}, result={"ok": True},
        ),
        tokens_input=130, tokens_output=28, latency_s=0.5,
    ))
    steps.append(Step(
        output_text="Refund of ¥99 issued for order A1.",
        tokens_input=100, tokens_output=20, latency_s=0.2,
    ))
    trajectory = Trajectory(steps=steps, final_answer="Refund of ¥99 issued for order A1.")
    trajectory.metadata["final_state"] = {
        "order": "A1", "refunded": True, "verified": verify,
    }
    return trajectory


def refund_agent(task: Task) -> Trajectory:
    """Always verifies, then refunds — should score 100%."""
    return _make_trajectory(task, verify=True)


def flaky_agent(task: Task) -> Trajectory:
    """Skips verification half the time — pass@1 ≈ 50%, pass^4 ≈ 6%."""
    return _make_trajectory(task, verify=random.random() < 0.5)
