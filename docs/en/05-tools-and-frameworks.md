# 05 Evaluation Tools and Frameworks

**English** | **[中文](../05-评测工具与框架.md)**

## 5.1 Three categories of tools

1. **Eval-running frameworks**: define tasks, run the agent, execute graders (offline regression);
2. **Observability + eval platforms**: collect production traces and run online/offline evaluation on them;
3. **Specialized eval libraries**: target specific dimensions (RAG, safety, component-level unit evals).

## 5.2 Mainstream tools compared

| Tool | Type | Highlights | Open source | Best for |
| --- | --- | --- | --- | --- |
| **LangSmith** (LangChain) | Platform | First-class trajectory evals: trajectory match / LLM judge / reference-trajectory comparison; deep LangGraph integration | No (free tier) | LangChain/LangGraph stacks |
| **Langfuse** | Platform | Open source, self-hostable; trace collection + dual-track code/LLM trajectory scoring + annotation queues | ✅ | Teams needing data control |
| **Inspect AI** (UK AISI) | Framework | A standard in academic/safety evals; clean task-solver-scorer abstraction; many public benchmark implementations | ✅ | Benchmark reproduction, safety evals |
| **OpenAI Evals** | Framework | Veteran open-source eval framework, registry pattern | ✅ | OpenAI ecosystem, custom evals |
| **DeepEval** | Library | pytest-style component evals; 50+ built-in metrics (incl. agent metrics: tool correctness, task completion) | ✅ | Unit-test-style evals in CI |
| **Promptfoo** | Library/CLI | Declarative YAML config; strong red-teaming; great for prompt and multi-model comparison | ✅ | Prompt iteration, red teams |
| **RAGAS** | Library | RAG-specific: faithfulness, answer relevance, context precision/recall | ✅ | RAG-type agents |
| **Braintrust** | Platform | Evals + dataset management + prompt playground in one | No | Product teams end-to-end |
| **Official harnesses** (AgentBench / OSWorld / WebArena) | Framework | Official environments for the corresponding benchmarks | ✅ | Benchmark reproduction & selection |

## 5.2b Community tiers and what they tell us (GitHub stars, 2026-12)

> Star snapshot from public counts (ReLE's [hot50 eval-repo list](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/GitHub热门评测repo.md), 2026-12). Stars measure adoption, not quality — but the **tier structure** is worth analyzing.

Layering the mainstream eval tools by popularity reveals a clear landscape:

- **Tier 1 (>20k): "observability + evals" platforms win** — Langfuse (32.9k), Promptfoo (24.2k), Opik (21.3k, Comet). What they share: capture the agent's traces first, then evaluate. Exactly doc 04's point — **without trajectory logging, every evaluation is hot air**.
- **Tier 2 (10–20k): frameworks and specialists** — DeepEval (17.5k, pytest-style), RAGAS (15.3k, RAG), lm-evaluation-harness (13.6k, EleutherAI, the base-model standard), Phoenix (11.0k, Arize).
- **Tier 3 (<10k): vertical and emerging** — garak (8.8k, NVIDIA vulnerability scanner), OpenCompass (7.3k, Shanghai AI Lab, 100+ datasets), VLMEvalKit (4.3k, OpenGVLab, multimodal), Agenta (4.5k, LLMOps), judgeval (1.1k, agent traces + RL/SFT post-training evals).

Two judgments of our own: ① choose tools by "can they archive complete trajectories" first, built-in metrics second — that is precisely why tier 1 wins; ② Chinese platforms are strong at **base-model** evaluation (OpenCompass / VLMEvalKit), but **agent-specific eval tooling is still built almost entirely by overseas teams** — which is exactly the space a lightweight self-built harness (like this repo's [evalkit](../../evalkit/)) fills.

## 5.3 How trajectory evaluation is typically implemented

Two mainstream paths for "how good is this trajectory":

**Code graders (zero LLM cost)** — rule-based signals:
- Same tool called with identical arguments ≥3 times in a row → loop alert;
- Step count exceeds the task budget;
- Blacklisted tools called / out-of-scope resources accessed;
- Blind retries without strategy change after tool errors.

**LLM judges (semantic dimensions)** — one call per dimension:
- Grounding: is every claim in the reply backed by a tool return;
- False completion: claiming "refund issued" while the tool returned failure;
- Goal completion: does the final state satisfy the task description;
- Off-topic usage: was the agent led astray into actions outside the task.

## 5.4 Selection advice

| Your situation | Recommended |
| --- | --- |
| Building on LangChain/LangGraph | LangSmith (platform) + official trajectory evals |
| Data cannot leave your network | Langfuse self-hosted / Inspect AI |
| Academic reproduction, safety evals | Inspect AI |
| Want evals as unit tests in CI | DeepEval + Promptfoo |
| RAG-heavy | RAGAS + a general platform |
| From scratch, full control | Skip frameworks: pytest + hand-written graders + trajectories saved as JSONL |

**Don't over-procure**: the core assets of evaluation are the **task set + graders + reference solutions**; platforms are just carriers. First get the minimal loop working (run 20 tasks → report → failure attribution), then adopt platforms as needed.

## 5.5 A minimal self-built eval pipeline (reference layout)

```
evals/
├── tasks/                  # Task definitions (YAML/JSON)
│   └── refund_001.yaml     # description + env init + grader config + reference solution
├── graders/
│   ├── deterministic.py    # final-state checks, loop detection, rule validation
│   ├── llm_judge.py        # per-dimension judge calls
│   └── human_queue.py      # spot-check queue
├── harness/
│   ├── runner.py           # spin up env → run agent → collect trajectory → grade
│   └── isolate.py          # clean container/snapshot per trial
├── runs/                   # per-run trajectories + scores + cost (JSONL)
└── report.py               # pass@1 / pass^k / CI / cost / failure taxonomy
```

Key disciplines:
- **Log complete trajectories** (per-step inputs/outputs/tool calls/latency/tokens) — no attribution otherwise;
- **Version your graders** — change the judge prompt and historical scores become incomparable;
- Reports always include **run cost**.

---

Previous: [04 Methodology](04-methodology.md) ｜ Next: [06 Challenges & Best Practices](06-challenges-and-best-practices.md) ｜ Back to [README](../../README.md)
