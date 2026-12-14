"""Grader interface."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models import GradeResult, Task, Trajectory


class Grader(ABC):
    """Scores one trajectory of one task.

    Priority rule (see docs 04): deterministic graders wherever possible,
    LLM judges only for semantic dimensions, humans for calibration.
    """

    name: str = "grader"

    @abstractmethod
    def grade(self, task: Task, trajectory: Trajectory) -> GradeResult:
        """Return a GradeResult; ``passed=None`` means unknown/insufficient evidence."""
        raise NotImplementedError
