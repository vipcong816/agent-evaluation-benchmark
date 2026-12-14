"""Command line interface.

Examples:
    python -m agent_eval run --tasks tasks.yaml --agent examples.toy_agent:refund_agent
    python -m agent_eval report --runs runs/runs-20261214-173000.jsonl
"""
from __future__ import annotations

import argparse
import importlib
import json
from pathlib import Path

from .harness import EvalHarness
from .models import RunResult, Task
from .report import render_markdown


def load_tasks(path: str) -> list[Task]:
    """Load tasks from a YAML or JSON file (a list or ``{"tasks": [...]}``)."""
    text = Path(path).read_text(encoding="utf-8")
    if path.endswith((".yaml", ".yml")):
        try:
            import yaml
        except ImportError as err:
            raise SystemExit(
                "pyyaml is required for YAML task files: pip install pyyaml "
                "(or use a JSON task file instead)"
            ) from err
        data = yaml.safe_load(text)
    else:
        data = json.loads(text)
    items = data["tasks"] if isinstance(data, dict) else data
    return [Task.from_dict(item) for item in items]


def load_agent(spec: str):
    """Resolve an agent callable from ``module:callable`` or ``module.callable``."""
    module_name, _, attribute = spec.replace(":", ".").rpartition(".")
    if not module_name:
        raise SystemExit(f"bad agent spec {spec!r}; expected 'module:callable'")
    module = importlib.import_module(module_name)
    return getattr(module, attribute)


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(
        prog="agent_eval", description="Minimal agent evaluation harness"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    run_parser = sub.add_parser("run", help="run a task suite")
    run_parser.add_argument("--tasks", required=True, help="YAML/JSON task file")
    run_parser.add_argument("--agent", required=True, help="module:callable -> Trajectory")
    run_parser.add_argument("--trials", type=int, default=None, help="override per-task trials")
    run_parser.add_argument("--workers", type=int, default=4)
    run_parser.add_argument("--out", default="runs", help="output directory")
    run_parser.add_argument("--k", type=int, default=4, help="k for pass^k in the report")

    report_parser = sub.add_parser("report", help="re-render a report from a runs JSONL")
    report_parser.add_argument("--runs", required=True)
    report_parser.add_argument("--k", type=int, default=4)
    report_parser.add_argument("--md", default=None, help="also write markdown to this path")

    args = parser.parse_args(argv)

    if args.command == "run":
        tasks = load_tasks(args.tasks)
        harness = EvalHarness(
            agent=load_agent(args.agent), max_workers=args.workers, out_dir=args.out
        )
        results = harness.run(tasks, trials=args.trials)
        markdown = render_markdown(results, k=args.k)
        report_path = Path(args.out) / f"{harness.last_runs_path.stem}-report.md"
        report_path.write_text(markdown, encoding="utf-8")
        print(markdown)
        print(f"\nruns:   {harness.last_runs_path}")
        print(f"report: {report_path}")
    else:
        results = [
            RunResult.from_dict(json.loads(line))
            for line in Path(args.runs).read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        markdown = render_markdown(results, k=args.k)
        if args.md:
            Path(args.md).write_text(markdown, encoding="utf-8")
        print(markdown)


if __name__ == "__main__":
    main()
