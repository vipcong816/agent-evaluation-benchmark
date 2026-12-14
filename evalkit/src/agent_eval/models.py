"""Core data models for agent evaluation.

A *task* describes what the agent should do and how it is graded.
A *trajectory* records what the agent actually did across multiple steps.
Graders attach results to a single run of a task (a *trial*).
"""
from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class ToolCall:
    """One tool invocation inside a trajectory."""

    name: str
    arguments: dict[str, Any] = field(default_factory=dict)
    result: Any = None
    error: Optional[str] = None

    def canonical_args(self) -> str:
        """Stable argument serialization used by loop/retry detection."""
        return json.dumps(self.arguments, sort_keys=True, default=str)


@dataclass
class Step:
    """One think -> act -> observe cycle."""

    thought: str = ""
    action: Optional[ToolCall] = None
    observation: str = ""
    output_text: str = ""  # assistant-visible text produced at this step
    tokens_input: int = 0
    tokens_output: int = 0
    latency_s: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "thought": self.thought,
            "action": None if self.action is None else {
                "name": self.action.name,
                "arguments": self.action.arguments,
                "result": self.action.result,
                "error": self.action.error,
            },
            "observation": self.observation,
            "output_text": self.output_text,
            "tokens_input": self.tokens_input,
            "tokens_output": self.tokens_output,
            "latency_s": self.latency_s,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Step":
        action = d.get("action")
        return cls(
            thought=d.get("thought", ""),
            action=None if action is None else ToolCall(
                name=action["name"],
                arguments=action.get("arguments", {}),
                result=action.get("result"),
                error=action.get("error"),
            ),
            observation=d.get("observation", ""),
            output_text=d.get("output_text", ""),
            tokens_input=d.get("tokens_input", 0),
            tokens_output=d.get("tokens_output", 0),
            latency_s=d.get("latency_s", 0.0),
        )


@dataclass
class Trajectory:
    """Everything the agent did during one trial.

    `metadata["final_state"]` is the conventional place to expose the
    environment's end state (db rows, files, ...); FinalStateGrader compares
    it against `task.expected_final_state`.
    """

    steps: list[Step] = field(default_factory=list)
    final_answer: Optional[str] = None
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def tool_calls(self) -> list[ToolCall]:
        return [s.action for s in self.steps if s.action is not None]

    @property
    def step_count(self) -> int:
        return len(self.steps)

    @property
    def tokens_input(self) -> int:
        return sum(s.tokens_input for s in self.steps)

    @property
    def tokens_output(self) -> int:
        return sum(s.tokens_output for s in self.steps)

    @property
    def latency_s(self) -> float:
        return sum(s.latency_s for s in self.steps)

    def to_dict(self) -> dict[str, Any]:
        return {
            "steps": [s.to_dict() for s in self.steps],
            "final_answer": self.final_answer,
            "metadata": self.metadata,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Trajectory":
        return cls(
            steps=[Step.from_dict(s) for s in d.get("steps", [])],
            final_answer=d.get("final_answer"),
            metadata=d.get("metadata", {}),
        )


@dataclass
class Task:
    """One evaluation task.

    Attributes:
        id: unique task id.
        description: full, unambiguous task prompt shown to the agent.
        expected_final_state: dict that FinalStateGrader subset-matches against
            ``trajectory.metadata["final_state"]``.
        reference_answer: reference short answer for match graders.
        trials: how many independent trials to run (>=4 recommended).
        step_budget: max steps before StepBudgetGrader fails the run.
        grader_configs: declarative grader list, e.g.
            ``[{"type": "final_state"}, {"type": "required_tools", "tools": ["lookup"]}]``.
        metadata: anything else (domain, difficulty, source, ...).
    """

    id: str
    description: str
    expected_final_state: Optional[dict[str, Any]] = None
    reference_answer: Optional[str] = None
    trials: int = 4
    step_budget: int = 30
    grader_configs: list[dict[str, Any]] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "Task":
        return cls(
            id=d["id"],
            description=d["description"],
            expected_final_state=d.get("expected_final_state"),
            reference_answer=d.get("reference_answer"),
            trials=int(d.get("trials", 4)),
            step_budget=int(d.get("step_budget", 30)),
            grader_configs=list(d.get("grader_configs", [])),
            metadata=d.get("metadata", {}),
        )


@dataclass
class GradeResult:
    """Outcome of one grader on one trajectory.

    ``passed=None`` means *unknown* (e.g. a judge with insufficient evidence).
    Never force a guess — see docs 04/06.
    """

    grader: str
    passed: Optional[bool]
    score: float = 0.0
    reason: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "grader": self.grader,
            "passed": self.passed,
            "score": self.score,
            "reason": self.reason,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "GradeResult":
        return cls(
            grader=d["grader"],
            passed=d.get("passed"),
            score=float(d.get("score", 0.0)),
            reason=d.get("reason", ""),
        )


@dataclass
class RunResult:
    """One finished trial: trajectory + grades + cost."""

    task_id: str
    trial_index: int
    trajectory: Trajectory = field(default_factory=Trajectory)
    grades: list[GradeResult] = field(default_factory=list)
    success: bool = False
    score: float = 0.0
    tokens_input: int = 0
    tokens_output: int = 0
    wall_time_s: float = 0.0
    error: Optional[str] = None
    run_id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "task_id": self.task_id,
            "trial_index": self.trial_index,
            "trajectory": self.trajectory.to_dict(),
            "grades": [g.to_dict() for g in self.grades],
            "success": self.success,
            "score": self.score,
            "tokens_input": self.tokens_input,
            "tokens_output": self.tokens_output,
            "wall_time_s": self.wall_time_s,
            "error": self.error,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "RunResult":
        return cls(
            run_id=d.get("run_id", uuid.uuid4().hex[:12]),
            task_id=d["task_id"],
            trial_index=int(d.get("trial_index", 0)),
            trajectory=Trajectory.from_dict(d.get("trajectory", {})),
            grades=[GradeResult.from_dict(g) for g in d.get("grades", [])],
            success=bool(d.get("success", False)),
            score=float(d.get("score", 0.0)),
            tokens_input=int(d.get("tokens_input", 0)),
            tokens_output=int(d.get("tokens_output", 0)),
            wall_time_s=float(d.get("wall_time_s", 0.0)),
            error=d.get("error"),
        )
