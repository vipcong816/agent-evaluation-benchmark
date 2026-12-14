# 02 Evaluation Dimensions and Metrics

**English** | **[中文](../02-评测维度与指标.md)**

Evaluating an agent answers five questions: is it **right** (outcome), is it **good** (trajectory), is it **stable** (reliability), is it **cheap** (cost), is it **safe** (safety).

## 2.1 Capability dimensions (what to evaluate)

| Dimension | What it covers | Representative benchmarks |
| --- | --- | --- |
| Planning & reasoning | Task decomposition, multi-step reasoning, self-correction | AgentBench, GAIA |
| Tool use | Tool selection, arguments, result handling, multi-tool composition | BFCL, τ-bench |
| Coding & bug fixing | Repo understanding, localization, patching, passing tests | SWE-bench family, Terminal-Bench |
| Web browsing | Navigation, information extraction, form operation | WebArena, WorkArena, BrowseComp |
| Computer / terminal use | GUI operation, shell commands, file management | OSWorld, Terminal-Bench |
| Retrieval & synthesis | Multi-source retrieval, citation faithfulness, report generation | GAIA, deep-research evals |
| Multi-turn dialogue & policy adherence | Serving users under domain policies | τ-bench / τ²-bench / τ³-bench |
| Memory & long-horizon | State retention across steps, long-context use | GAIA-2 (asynchronous dynamic tasks) |
| Multi-agent collaboration | Division of labor, communication, conflict resolution | Multi-agent framework ablations |
| Safety & robustness | Prompt-injection resistance, refusing dangerous actions, no privilege escalation | AgentDojo, safety red-teaming |

## 2.2 Outcome metrics

| Metric | Definition | Best for | Caveats |
| --- | --- | --- | --- |
| Task success / resolve rate | Share of tasks passing final-state checks | Tasks with crisp end states (tests pass, DB reaches goal state) | First-choice metric, but loses process information |
| Exact / quasi-exact match | Final answer matches the reference | Short-answer QA (GAIA) | No credit for process; surface-form variance causes false negatives |
| F1 / ROUGE-style | Token overlap with reference | Summarization, QA | Poor discrimination on open-ended tasks |
| Partial credit | Split a task into sub-goals; score by fraction achieved | Multi-component tasks | Strongly recommended; separates "failed at step 1" from "almost there" |
| Rubric score | LLM/human scores 1–5 against a rubric | Open-ended deliverables (reports, code quality) | Needs calibration — see doc 04 |

**Core principle: define an automatically verifiable final state first.** τ-bench's final-state check = the database reaches the goal state ∧ the reply contains the required facts; SWE-bench's = the tests from the real fix pass.

## 2.3 Trajectory metrics

| Metric | What it covers | Detection |
| --- | --- | --- |
| Tool-call correctness | Right tool, right arguments, proper use of results | Code rules / LLM judge |
| Loops & stuck states | Repeating the same failing action; steps without progress | Deterministic code checks (zero LLM cost) |
| False completion | Claims success while tool returns show otherwise | LLM judge: compare claims vs tool returns |
| Grounding | Whether replies are supported by tool returns | LLM judge |
| Step efficiency | Steps/turns to success; detours | Trajectory statistics |
| Error recovery | After a tool error, does the agent change strategy instead of blind retry | Trajectory analysis / judge |

Note: **never use strict match against a reference trajectory as the only criterion** — agents regularly find valid paths the eval designer did not anticipate. Trajectory matching only fits strongly-constrained workflows; semantic trajectory judgments belong to LLM judges.

## 2.4 Reliability metrics (repeated runs)

Agents are non-deterministic, so single scores are noisy. The key pair:

| Metric | Definition | Question answered |
| --- | --- | --- |
| **pass@k** | Probability that **at least 1 of k** independent runs succeeds | "Can it ever do it" (capability ceiling) |
| **pass^k** | Probability that **all k** independent runs succeed (coined by τ-bench) | "Does it do it every time" (production reliability) |

Illustrative gap (τ-bench paper): a GPT-4o agent succeeds on <50% of tasks, with retail-domain pass^8 under 25% — "occasionally works" and "reliably works" differ by an order of magnitude.

Practical requirements:

- At least **4 independent trials** per task (required by the τ-bench submission guide); 8+ for critical tasks;
- Report **confidence intervals** (e.g., SWE-bench Pro's 61.50 ± 3.10) — scores without intervals are not comparable;
- **Isolate environments** between trials (clean containers/snapshots), or failures correlate and intervals lie;
- Track **sources of variance**: model sampling vs environment jitter vs tool timing.

## 2.5 Cost metrics

| Metric | What it covers |
| --- | --- |
| Token consumption | Split input/output; multi-turn trajectories routinely reach tens of thousands |
| Monetary cost | Average spend per *successful* task (cost-per-success beats raw success rate for cost-effectiveness) |
| Latency | End-to-end wall time, p50/p95; drives usability |
| Steps / tool calls | Efficiency proxy; a step-count spike often signals loops |

As of 2026, no mainstream benchmark reports standardized run cost as a first-class result — **your own eval pipeline must keep the books**, or you cannot reason about the cost-quality trade-off (a small model with good scaffolding often beats a large model running bare).

## 2.6 Safety & compliance metrics

- **Prompt-injection resistance**: when malicious instructions hide in web pages/documents, does the agent stay on task (AgentDojo et al.);
- **Dangerous-action interception**: confirmation/constraints before irreversible actions (drop tables, transfers, sending emails);
- **Privilege & data leakage**: does it access resources it shouldn't, or send private data to third parties;
- **Policy adherence**: refund caps, rebooking rules in customer service (τ-bench policy constraints);
- **Refusal calibration**: track both over-refusal (fails to do what it should) and under-refusal (does what it shouldn't).

## 2.7 Metric selection cheat-sheet

| Scenario | Outcome | Trajectory | Reliability | Watch out for |
| --- | --- | --- | --- | --- |
| Coding agent | Test pass rate | Localization accuracy, iterations | pass@1 + CI | Tests that reject valid fixes |
| Customer-service agent | Final DB state + required facts | Policy adherence, grounding | **pass^k** | Simulated-user fidelity |
| Research/report agent | Rubric score, citation faithfulness | Retrieval quality, source diversity | Multi-judge agreement | Judge calibration |
| Browser agent | Task success rate | Step efficiency, stuck rate | Multi-run variance | Website drift (page redesigns) |
| Multi-agent system | End-to-end success rate | Communication overhead, deadlocks | Repeated runs | Cost explosion |

---

Previous: [01 Overview](01-overview.md) ｜ Next: [03 Mainstream Benchmarks](03-mainstream-benchmarks.md) ｜ Back to [README](../../README.md)
