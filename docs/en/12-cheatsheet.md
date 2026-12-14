# 12 Agent Evaluation Cheatsheet

**English** | **[中文](../12-评测速查手册.md)**

> One page to bookmark: metrics, grader decision tree, benchmark quick-pick, judge rules, launch checklist. Details live in the linked docs.

## ① Metrics at a glance

| Metric | Formula / meaning | When to use |
| --- | --- | --- |
| pass@1 | successes / trials | base metric, always report |
| pass@k | `1 - C(n-c,k)/C(n,k)` — ≥1 success in k runs | "capability ceiling" (research) |
| pass^k | `C(c,k)/C(n,k)` — **all k runs succeed** | "production reliability" (from τ-bench) |
| 95% CI | Wilson interval (mandatory for small n) | scores without CI are not comparable |
| Partial credit | fraction of sub-goals achieved | multi-component tasks; separates "close" from "nowhere" |
| Cost per success | total spend ÷ successful tasks | cost-effectiveness (beats raw success rate) |

See [doc 02](02-dimensions-and-metrics.md).

## ② Grader decision tree

```mermaid
flowchart TD
    A[What needs grading] --> B{Can code verify it?}
    B -- "yes: tests / final state / match / rules" --> C[Deterministic grader<br/>free, reproducible]
    B -- "no: semantic judgment" --> D{Is the evidence<br/>always in the trace?}
    D -- "yes" --> E[LLM judge<br/>one dimension + unknown escape + pinned version]
    D -- "needs domain expertise" --> F[Human expert review<br/>also calibrates judges]
    C --> G{High-stakes / safety?}
    E --> G
    G -- "yes" --> F
    G -- "no" --> H[Ship it]
```

See [doc 04](04-methodology.md).

## ③ Benchmark quick-pick (status 2026-12)

| Scenario | First choice | Alternatives | Watch out |
| --- | --- | --- | --- |
| Coding | Terminal-Bench | Multi-SWE-bench (non-Python) | SWE-bench Verified deprecated (contamination), Pro ~30% defective |
| Tool calling | BFCL | ToolBench, ToolSandbox | per-call correctness ≠ long-horizon |
| Customer service | τ³-bench (pass^k) | xbench-Profession | single-run rates hide instability |
| Web | WebArena (offline) + Online-Mind2Web (online) | WebCanvas | static snapshots go stale |
| Chinese-web search | BrowseComp-ZH, xbench-DeepSearch | WebWalker, WideSearch | EN benchmarks don't cover the Chinese web |
| Deep research reports | DeepResearch Bench | GAIA-2 | GAIA is saturated (94.35%) |
| Desktop GUI | OSWorld | MMBench-GUI, WindowsAgentArena | — |
| Mobile | AndroidWorld | AndroidLab, Mobile-Bench | — |
| Safety | AgentDojo + OS-Harm | RiOSWorld, AgentHarm | — |

See [doc 08](08-china-and-international-benchmarks.md) (60+ panorama), [doc 10](10-international-benchmarks.md) (profiles), [doc 09](09-benchmark-results.md) (results).

## ④ Six rules for LLM judges

1. **One dimension per call**;
2. Always keep an **"unknown" escape**;
3. **Pin the judge version**, temperature 0; calibrate on a human-labeled subset (watch the false-pass rate);
4. **Majority-vote** important judgments 2–3×;
5. Pairwise comparisons: **run both orders**;
6. **Never judge what code can check.**

Ready-made prompt templates: [doc 11](11-judge-prompt-library.md).

## ⑤ Pre-launch checklist

- [ ] Tasks unambiguous (everything the grader checks is derivable from the description) + reference solution per task
- [ ] ≥4 isolated trials per task (clean container/snapshot)
- [ ] Report pass@1 + pass^k + 95% CI + cost
- [ ] Full trajectories logged (steps/tools/tokens/latency)
- [ ] Judges calibrated (human subset, false-pass rate)
- [ ] For 0%-pass tasks, suspect the task first
- [ ] Safety: injection, privilege escalation, dangerous-action confirmation, misuse compliance
- [ ] Failure cases get human attribution and flow back into the eval set

See [doc 06](06-challenges-and-best-practices.md).

## ⑥ Quick start (30 minutes)

```bash
git clone https://github.com/vipcong816/agent-evaluation-benchmark
cd agent-evaluation-benchmark/evalkit
pip install pyyaml
# Linux/Mac: PYTHONPATH=src python -m agent_eval run --tasks examples/tasks.yaml --agent examples.toy_agent:refund_agent
# Windows :  $env:PYTHONPATH="src"; python -m agent_eval run --tasks examples/tasks.yaml --agent examples.toy_agent:refund_agent
```

Bring your own agent: implement `(Task) -> Trajectory` (see [evalkit README](../../evalkit/README.md)).

---

Previous: [11 Judge Prompt Library](11-judge-prompt-library.md) ｜ Back to [README](../../README.md)
