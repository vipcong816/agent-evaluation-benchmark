"""agent_eval — minimal, zero-dependency toolkit for evaluating LLM agents.

Implements the methodology from the companion docs:
- deterministic graders first, LLM judges only for semantic dimensions (doc 04);
- reliability statistics: pass@k / pass^k / confidence intervals (doc 02);
- cost as a first-class metric (docs 02/05/06).
"""

from .models import GradeResult, RunResult, Step, Task, ToolCall, Trajectory
from .harness import AgentFn, EvalHarness, Scorer, build_grader
from .stats import pass_at_k, pass_caret_k, summarize, wilson_ci

__version__ = "0.1.0"

__all__ = [
    "GradeResult",
    "RunResult",
    "Step",
    "Task",
    "ToolCall",
    "Trajectory",
    "AgentFn",
    "EvalHarness",
    "Scorer",
    "build_grader",
    "pass_at_k",
    "pass_caret_k",
    "summarize",
    "wilson_ci",
    "__version__",
]
