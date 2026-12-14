# evalkit — minimal agent evaluation toolkit

**English** | **[中文](README_CN.md)**

Zero-dependency (stdlib-only core), framework-agnostic toolkit that turns the methodology in [`docs/`](../docs/en/01-overview.md) into runnable code:

- **Deterministic graders first** — final-state subset match, exact/regex match, loop detection, blind-retry detection, step budget, tool blacklist/required list (docs 04/05);
- **LLM-as-a-Judge done right** — one call per rubric dimension, an `"unknown"` escape, multi-pass majority voting, judge version pinning (docs 04/06);
- **Reliability statistics** — unbiased `pass@k`, τ-bench's `pass^k`, Wilson confidence intervals, cost accounting (docs 02);
- **Harness + report** — N isolated trials per task, concurrent execution, incremental JSONL logging, markdown reports with failure taxonomy (docs 01/05).

## Install & run (Python ≥ 3.10)

```bash
# no dependencies required for the core; pyyaml only for YAML task files
pip install pyyaml   # optional

# run the offline example (toy agent, no API key needed)
cd evalkit
PYTHONPATH=src python -m agent_eval run --tasks examples/tasks.yaml --agent examples.toy_agent:refund_agent
# Windows PowerShell: $env:PYTHONPATH="src"; python -m agent_eval run ...
```

Output (abridged):

```
| Task       | Trials | pass@1 | 95% CI          | pass^4 | Score | Avg tokens |
| refund-001 | 4      | 100.0% | [51.0%, 100.0%] | 100.0% | 1.00  | 563        |
```

## Use it with your own agent

Your agent is any callable `(Task) -> Trajectory` — wrap LangGraph, AutoGen, or a raw API loop:

```python
from agent_eval import EvalHarness, Task, Trajectory, Step, ToolCall
from agent_eval.graders.llm_judge import RubricJudge   # needs an API key (see below)

def my_agent(task: Task) -> Trajectory:
    traj = ...            # run your agent loop here
    traj.metadata["final_state"] = {"db_row_1": "..."}  # expose the end state
    return traj

harness = EvalHarness(
    agent=my_agent,
    graders=[RubricJudge(passes=2)],   # semantic dims, majority-voted
    out_dir="runs",
)
results = harness.run(tasks, trials=4)  # >=4 trials, always
```

Judge endpoint (any OpenAI-compatible API — OpenAI, DeepSeek, Qwen, vLLM, …):

```bash
export AGENT_EVAL_JUDGE_BASE_URL=https://api.openai.com/v1
export AGENT_EVAL_JUDGE_API_KEY=sk-...
export AGENT_EVAL_JUDGE_MODEL=gpt-4o-mini   # pin the version!
```

## Task files (YAML or JSON)

```yaml
tasks:
  - id: refund-001
    description: "Verify the customer, then refund order A1 (policy: verify BEFORE refund)."
    trials: 4
    step_budget: 10
    expected_final_state: {order: A1, refunded: true, verified: true}
    grader_configs:
      - type: final_state            # subset-match on trajectory.metadata["final_state"]
      - type: required_tools
        tools: [lookup_order, verify_customer, refund]
      - type: loop_detection
      - type: blind_retry
      - type: step_budget
```

Grader types: `final_state`, `exact_match`, `regex_match` (+`pattern`), `loop_detection`, `blind_retry`, `step_budget` (+`budget`), `tool_blacklist` (+`tools`), `required_tools` (+`tools`).

## Layout

```
evalkit/
├── src/agent_eval/
│   ├── models.py          # Task / Trajectory / Step / ToolCall / GradeResult / RunResult
│   ├── graders/
│   │   ├── deterministic.py  # final_state, match, loops, retries, budget, tool lists
│   │   └── llm_judge.py      # RubricJudge: per-dimension, unknown escape, majority vote
│   ├── stats.py           # pass@k, pass^k, Wilson CI, per-task/overall summaries
│   ├── harness.py         # EvalHarness (trials, concurrency, JSONL) + Scorer (all/any/weighted + hard gates)
│   ├── report.py          # markdown reports + failure taxonomy
│   └── cli.py             # run / report subcommands
├── examples/              # offline toy agent + task suite
└── tests/                 # 39 unit tests (stdlib unittest)
```

## Design rules (from the docs)

1. Grade **outcomes, not paths** — trajectory matchers only where a step is truly mandatory;
2. `passed=None` means **unknown** — never force a guess (judges get an explicit escape);
3. Report **pass@1 + pass^k + 95% CI + cost** — never a bare single-run score;
4. **Pin the judge model** and version your graders — otherwise history is not comparable;
5. The harness logs full trajectories to JSONL so failures can be attributed later.

## Tests

```bash
cd evalkit
python -m unittest discover -s tests -v   # 39 tests, no dependencies
```

License: CC BY 4.0 (same as the repo).
