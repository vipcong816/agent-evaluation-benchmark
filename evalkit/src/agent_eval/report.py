"""Markdown / console reports: pass@1, pass^k, CI, cost, failure taxonomy."""
from __future__ import annotations

from collections import Counter

from .models import RunResult
from .stats import overall, summarize


def _mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def render_markdown(results: list[RunResult], k: int = 4) -> str:
    """Render a full markdown report for a list of run results."""
    stats = summarize(results, k=k)
    totals = overall(results)
    pass_caret_values = [s.pass_caret_k for s in stats if s.pass_caret_k is not None]

    lines = [
        "# Agent Evaluation Report",
        "",
        f"- Tasks: {len(stats)}",
        f"- Trials: {totals.get('trials', 0)}",
        f"- Overall pass@1: {totals.get('success_rate', 0.0):.1%}",
    ]
    if pass_caret_values:
        lines.append(f"- Mean pass^{k}: {_mean(pass_caret_values):.1%}")
    lines += [
        f"- Total tokens: {totals.get('total_tokens', 0)}",
        f"- Total wall time (s): {totals.get('total_wall_time_s', 0.0):.1f}",
        f"- Errored trials: {totals.get('errors', 0)}",
        "",
        f"| Task | Trials | pass@1 | 95% CI | pass^{k} | Score | Avg tokens | Avg time (s) | Errors |",
        "| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for s in stats:
        pass_caret = f"{s.pass_caret_k:.1%}" if s.pass_caret_k is not None else "—"
        lines.append(
            f"| {s.task_id} | {s.trials} | {s.pass_at_1:.1%} "
            f"| [{s.ci_low:.1%}, {s.ci_high:.1%}] | {pass_caret} | {s.mean_score:.2f} "
            f"| {s.avg_tokens:.0f} | {s.avg_wall_time_s:.1f} | {s.errors} |"
        )

    failures = Counter()
    for result in results:
        for grade in result.grades:
            if grade.passed is False:
                failures[grade.grader] += 1
    if failures:
        lines += [
            "",
            "## Failure taxonomy (grader level)",
            "",
            "| Grader | Failed trials |",
            "| --- | ---: |",
        ]
        for name, count in failures.most_common():
            lines.append(f"| {name} | {count} |")
    return "\n".join(lines)
