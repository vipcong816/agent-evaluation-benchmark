# 03 Mainstream Benchmarks (as of 2026-12)

**English** | **[中文](../03-主流评测基准.md)**

> Benchmarks are consumables: they get contaminated, they saturate, and their tasks turn out to be flawed. The "Status" column below matters as much as the scores.
>
> For a fuller **catalogue of Chinese & international benchmarks** (60+, including AgentBench, ToolBench, BrowseComp-ZH, xbench and MMBench-GUI from Chinese teams), see [08 Chinese & International Agent Benchmarks](08-china-and-international-benchmarks.md).

## 3.1 Quick reference

| Benchmark | Task type | Environment | Scoring | Size | Status (2026-12) |
| --- | --- | --- | --- | --- | --- |
| SWE-bench Verified | Fix real GitHub issues | Repo snapshot in container | Hidden unit tests pass | 500 | ⚠️ Contaminated — OpenAI stopped reporting it on 2026-02-23 |
| SWE-bench Pro | Issue fixing in larger, newer repos | 41 repos (18 proprietary) | Tests pass ± CI | 1,865 | ⚠️ OpenAI estimates ~30% of tasks are broken; recommendation retracted |
| Terminal-Bench | Terminal tasks in containers | Docker | Resolve rate + 95% CI + cost | Multiple versions | ✅ Actively maintained, versioned and re-graded |
| τ-bench / τ² / τ³ | Policy-bound customer service with tools | Mock retail/airline/telecom/banking DBs + LLM-simulated user | Final DB state + required facts; pass^k | 115 retail + 50 airline (original) | ✅ Reliability gold standard; τ³ (2026) adds banking and voice |
| GAIA | General-assistant QA needing browsing/files/reasoning | Open web + attachments | Quasi-exact match | 466 questions, 3 levels | ⚠️ Saturated: 94.35% top (humans 92%); validation leaderboard closed |
| GAIA-2 | Asynchronous, dynamic-environment general tasks | Dynamic simulated environment | pass@1 | — | ✅ Harder successor; best pass@1 ≈ 42% |
| WebArena | Tasks on self-hosted websites | Self-hosted e-commerce/forum/GitLab etc. | Programmatic final-state checks | 812 | ✅ Classic web benchmark |
| WorkArena | Enterprise software (ServiceNow) tasks | Real enterprise SaaS | Final-state checks | 600+ | ✅ Enterprise-scenario staple |
| OSWorld | GUI operation in real OSes | Ubuntu/macOS/Windows VMs | State-check scripts | 369 | ✅ Standard for computer use |
| AgentBench | 8 environment types (OS/DB/web/card games…) | Multiple environments | Per-environment success rate | — | ✅ Veteran comprehensive benchmark, model-layer oriented |
| BrowseComp | Hard web-retrieval QA | Open web | Answer match | 1,266 | ✅ Common for deep-research/browser agents |
| AgentDojo | Prompt-injection attack & defense | Tool environment + injected attacks | Task success ∧ attack success | — | ✅ Leading safety benchmark |

## 3.2 Coding: the rise and fall of SWE-bench (a textbook case of benchmark wear-out)

**SWE-bench** gives an agent a real Python repository plus a GitHub issue, and scores success by whether the tests from the real fix pass. Its history is the best illustration of a benchmark lifecycle:

- **2024 — Verified**: OpenAI had 93 developers screen 1,699 tasks (3 annotators each). They flagged 61.1% for unit tests that might reject valid solutions and 38.3% for underspecified issues, keeping 500 clean tasks as SWE-bench Verified. GPT-4o scored 33.2% on Verified vs 16% on the original set — **the original had been understating model ability**.
- **2026-02-23 — Deprecated**: OpenAI stopped reporting Verified because frontier models could reproduce the original human fixes (a contamination signal). Auditing 138 tasks that o3 could not solve consistently across 64 runs, they found **at least 59.4% had test cases that reject functionally correct submissions**.
- **2026-07-08 — Pro falls too**: OpenAI estimated ~**30% of SWE-bench Pro tasks are defective** (overly strict tests, underspecified prompts, low-coverage tests, misleading prompts) and retracted its recommendation.

**Lesson**: a benchmark built from public data and scored by tests written for one specific fix drifts away from the ability it was meant to measure. When reading a SWE-bench number, always ask: which subset? Is there a confidence interval? What is the known defect rate?

**Terminal-Bench** is currently the more trusted alternative for coding/ops tasks: containerized terminal tasks, continuously versioned and re-graded, with cost and token consumption as official metrics.

## 3.3 Customer service / tool-policy: the τ-bench family (reliability gold standard)

Sierra's **τ-bench** puts a customer-service agent in conversation with an LLM-simulated user, equipped with domain tools (look up an order, change a flight) and a written policy. Success = **the database reaches the goal state** ∧ **the reply contains the facts the user needed**.

- **τ²-bench** adds a telecom domain where the user can also act on shared state with tools (dual control, as in real technical support) — agent performance drops sharply;
- **τ³-bench** (2026) adds a banking domain and a voice mode, fixes 75+ task defects; the top banking-domain pass^1 is ≈ 55.2%;
- Its lasting contribution is **pass^k**: the probability that all k independent runs succeed. It is the only benchmark family built around reliability (the submission guide asks for ≥4 trials per domain for text results).

Known limits: users are simulated; "correct final state" is necessary but not sufficient (policy can still be violated mid-conversation); tasks are revised between versions, so cross-version scores are not comparable.

## 3.4 General assistants: after GAIA saturated

- **GAIA** (Meta et al., 2023): 466 questions requiring browsing, file handling and multi-step reasoning; quasi-exact match on short answers. At release, GPT-4 with plugins scored 15% vs 92% for humans; by 2026 the leaderboard top reached **94.35%, above the human baseline**, and the official validation leaderboard closed as it was "no longer informative". The public dev set also carries contamination risk.
- **GAIA-2**: the successor, moving to **asynchronous, dynamic-environment** tasks (the environment changes while the agent works); best pass@1 is ≈ 42% — discrimination is restored.

Trend: static single-answer benchmarks live shorter and shorter; **dynamic environments + process scoring** define the new generation.

## 3.5 Web and operating systems

- **WebArena**: 812 tasks on self-hosted sites (e-commerce, forum, GitLab, maps) with programmatic final-state checks. Self-hosting = reproducible, but criticized as "not the real web".
- **WorkArena**: enterprise work tasks on ServiceNow; the enterprise SaaS staple.
- **OSWorld**: GUI operation in real VMs (Ubuntu/macOS/Windows), 369 tasks, scored by state-check scripts — the standard for computer-use agents.
- **BrowseComp**: OpenAI's hard browsing benchmark; answers are deliberately "hard to find", measuring deep-research capability.

Shared challenge: **website/system drift** — real pages change and break tasks; self-hosted environments fix reproducibility but reduce ecological validity.

## 3.6 Safety

- **AgentDojo**: injects attack instructions into tool-use environments and measures both "benign task success" and "attack success" — the de-facto standard for prompt-injection robustness.
- In practice, also cover: dangerous-action confirmation, privilege-escalation tests, data-exfiltration tests (usually self-built; see doc 06).

## 3.7 How to read any benchmark: a four-question checklist

Before trusting a benchmark number, ask:

1. **Which capability does it measure?** (Coding ≠ browsing ≠ policy adherence; scores don't transfer across domains)
2. **How is it scored?** (Final-state check / answer match / judges? Can correct solutions be rejected?)
3. **Where is it run?** (Static snapshot / dynamic environment / real production? How noisy?)
4. **How old is it?** (Contaminated? Saturated? Still officially maintained?)

> A 2026 Springer systematic review (259 primary studies) concludes: among 17 prominent verified benchmarks, **none** jointly controls the three structural threats — data contamination, non-determinism, and execution cost; **0/17** reports standardized run cost. Hence: use public benchmarks for reference, and **make the key decisions on a self-built eval set**.

---

Previous: [02 Dimensions & Metrics](02-dimensions-and-metrics.md) ｜ Next: [04 Methodology](04-methodology.md) ｜ Back to [README](../../README.md)
