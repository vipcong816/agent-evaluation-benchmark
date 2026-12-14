# 01 Evaluation Overview

**English** | **[中文](../01-评测概述.md)**

## 1.1 What is an agent, and why is evaluating it special

**AI agents** are LLM-centric systems that loop through *perceive the environment → plan → call tools / act → observe the result → re-plan*. Typical forms: coding assistants, deep research, customer-service bots, browser / computer-use agents, data-analysis agents.

The fundamental difference from traditional LLM evaluation (single-turn QA, static text generation) is captured by the **dependent-step test** proposed in a 2026 Springer systematic review:

> If the later steps of a task **depend** on environment state changed by earlier actions, it is an agent evaluation; otherwise it is a static NLP evaluation or prompt engineering.

Four direct consequences:

| Traditional LLM eval | Agent eval |
| --- | --- |
| input → output, single-point scoring | input → **trajectory** (multi-step action sequence) → final environment state |
| Mostly deterministic; one run suffices | **Highly non-deterministic**; repeated runs required |
| Clear right/wrong (MCQ / exact match) | Widespread **partial success**, multiple **equally valid paths** |
| Cost is mostly inference | Plus **environment cost**: containers, browsers, real APIs, wall time |

## 1.2 Why agent evaluation is hard

1. **Non-determinism**: temperature, tool-return timing, and environment jitter can change outcomes across identical runs. A single-run success rate means little — report the distribution over repeated runs (see pass^k).
2. **Hard attribution over long trajectories**: when a task fails, was it planning, tool use, or the environment? Final-state-only scoring cannot tell; you need trajectory-level analysis.
3. **Many equivalent paths**: hard-coding "must call A→B→C in this order" punishes valid alternatives the agent discovers. Consensus: **grade what it produced, not the path it took**.
4. **Partial success is the norm**: a support agent that identifies the problem and verifies the customer but fails the refund is meaningfully better than one that fails at turn one — partial credit is required.
5. **The environment itself adds noise**: shared-state contamination (leftover files, caches, git history) and correlated failures from resource exhaustion break trial independence and distort results.
6. **Cost**: one task can take tens of minutes and tens of thousands of tokens, plus container/browser orchestration. As of 2026, none of the 17 mainstream verified benchmarks reports standardized run cost as a first-class result.

## 1.3 Three evaluation layers

| Layer | What is evaluated | Typical methods |
| --- | --- | --- |
| **Model** | Base capabilities: planning, tool calling, instruction following | Public benchmarks (AgentBench, BFCL, …) |
| **Framework** | Effect of orchestration design (ReAct / Plan-Execute / multi-agent) | Ablations: fix model and tasks, swap framework/prompts |
| **System** | End-to-end product: task success, latency, cost, user satisfaction | Self-built eval set + production telemetry + online A/B |

Practical advice: **public benchmarks for selection and regression baselines; a self-built eval set for product iteration.** The former prevents regressions, the latter reflects your real distribution.

## 1.4 Anatomy of a complete evaluation

```
Task suite
   ├─ Task description: unambiguous; contains everything success requires
   ├─ Environment: reproducible, isolated per trial (clean container / DB snapshot)
   ├─ Reference solution: proves solvability and validates grader config
   └─ Graders: deterministic code > LLM judge > human

Harness
   ├─ Same agent config as production (model, tools, system prompt)
   ├─ ≥4 repeated trials per task, isolated from one another
   └─ Log full trajectories + cost (tokens, wall time, steps)

Report
   ├─ Success rate + confidence interval / pass^k
   ├─ Cost distribution, failure taxonomy
   └─ Comparison vs baseline / history
```

> Anthropic's rule of thumb: when a frontier model scores pass@100 = 0% on a task, **suspect the task or the grader first**, not the model.

## 1.5 Where evaluation sits in the development loop

```
Selection:    public benchmarks for horizontal comparison → shortlist models/frameworks
   ↓
Development:  small self-built set (20–50 representative tasks) → regression on every change
   ↓
Pre-launch:   larger set + multi-run reliability (pass^k) + safety red-teaming
   ↓
Post-launch:  sampled production-trace evals + online metrics + failures flow back into the set
```

The key loop: **production failure → classify → write as eval task → fix → prevent regression**. An eval set is a living asset.

---

Next: [02 Dimensions & Metrics](02-dimensions-and-metrics.md) ｜ Back to [README](../../README.md)
