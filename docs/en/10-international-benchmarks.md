# 10 English (International) Benchmark Datasets in Detail

**English** | **[中文](../10-英文基准数据集详解.md)**

> [Doc 08](08-china-and-international-benchmarks.md) is the 60+ benchmark cheat-sheet; this doc profiles the **~20 most important English (international) benchmarks** one by one: task format, environment, scoring, leaderboard status, and when to use them. For published scores see [doc 09](09-benchmark-results.md). Verified through **2026-12**.

## 10.1 Coding

### SWE-bench family (Princeton, 2023)

- **Position**: the de-facto standard for coding agents — "here's an issue, give me a patch".
- **Tasks**: real Python repo + real GitHub issue; the agent produces a diff.
- **Variants & size**: Full 2,294 / Lite 300 / **Verified 500** (human-screened clean subset) / Multimodal / Multilingual / **Pro 1,865** (41 larger, newer repos, some proprietary).
- **Environment**: Dockerized repo snapshots frozen at the issue's commit.
- **Scoring**: hidden unit tests from the real fix → % resolved.
- **Status (2026-12)**: ⚠️ Verified deprecated by OpenAI in 2026-02 (contamination; 59.4% of audited problematic tasks had tests rejecting functionally correct patches); Pro ~30% defective, recommendation retracted 2026-07. Always read the subset and the confidence interval.
- **Links**: [swebench.com](https://www.swebench.com/) ｜ Use for: regression baselines, rough comparisons (cite with care).

### Terminal-Bench (Stanford / Laude, 2025)

- **Position**: the more trusted coding/ops benchmark after SWE-bench's credibility erosion.
- **Tasks**: real terminal jobs in containers (build, debug, deploy, data wrangling); continuously versioned.
- **Environment**: Docker; isolated container per task.
- **Scoring**: resolve rate + 95% CI, **with cost and tokens as official metrics** (a rare, welcome practice).
- **Links**: [tbench.ai](https://www.tbench.ai/) ｜ Use for: the current first-choice coding/ops benchmark.

### MLE-bench (OpenAI, 2024)

- **Position**: measures "can AI do ML engineering".
- **Tasks**: 75 real Kaggle competitions, end-to-end: data prep, training, tuning, submission.
- **Scoring**: Kaggle leaderboard–calibrated **medal rate** (bronze threshold is the headline metric).
- **Links**: [github.com/openai/mle-bench](https://github.com/openai/mle-bench) ｜ Use for: ML-engineering / AI-R&D agents.

### Cybench (Stanford, 2024)

- **Position**: cybersecurity offense/defense agents.
- **Tasks**: 40 real CTF challenges (with subtask decomposition for partial credit).
- **Scoring**: solve rate (flag captured).
- **Use for**: security research, offensive capability assessment.

## 10.2 Tool use

### BFCL (UC Berkeley, 2024)

- **Position**: the default leaderboard for function calling.
- **Tasks**: single/multi-turn calls, parallel calls, nesting, and relevance detection ("should I call at all"); v3/v4 continuously updated.
- **Scoring**: AST structural match + executability checks (executable cases judged on results).
- **Links**: [gorilla.cs.berkeley.edu/leaderboard](https://gorilla.cs.berkeley.edu/leaderboard) ｜ Use for: base tool-calling comparison of models/frameworks. Note: measures per-call correctness, not long-horizon tasks.

### τ-bench / τ²-bench / τ³-bench (Sierra, 2024–2026)

- **Position**: the reliability gold standard for **policy-bound, multi-turn customer-service agents**; origin of pass^k.
- **Tasks**: multi-turn dialogue with an LLM-simulated user, using domain tools (look up an order, change a flight) under a written policy. τ² adds a telecom domain with dual control (the user can also change shared state); τ³ (2026) adds banking and a voice mode.
- **Scoring**: final database state match ∧ reply contains required facts; **pass^k** (all k runs succeed).
- **Limits**: simulated users; correct end state ≠ compliant process.
- **Links**: [github.com/sierra-research/tau2-bench](https://github.com/sierra-research/tau2-bench) ｜ Use for: customer-service / business-process agents, especially where stability (pass^k) matters.

### ToolSandbox (Apple, 2024)

- **Position**: fills the gap between BFCL and τ-bench — **stateful** tool interaction.
- **Tasks**: ~1,000 scenarios where tool calls change world state, with dependencies and milestones between tasks.
- **Scoring**: milestone trajectory + final-state match.
- **Links**: [github.com/apple/ToolSandbox](https://github.com/apple/ToolSandbox) ｜ Use for: tool systems where state dependencies, side effects, and irreversible actions matter.

### AppWorld (Stony Brook / Salesforce, 2024)

- **Position**: high-fidelity agent evaluation over an everyday-app ecosystem.
- **Tasks**: 750 complex tasks across 9 simulated daily apps (email, calendar, payments, music…), often requiring cross-app composition; includes many distractor apps.
- **Environment**: fully executable app engine with realistic API semantics.
- **Scoring**: programmatic final-state checks (data-state diff).
- **Links**: [github.com/StonyBrookNLP/appworld](https://github.com/StonyBrookNLP/appworld) ｜ Use for: deep evaluation of personal-assistant agents.

## 10.3 Web

### WebArena (CMU, 2023)

- **Position**: the classic web-agent benchmark (812 tasks).
- **Environment**: **self-hosted** e-commerce / forum / GitLab / CMS / maps — reproducibility is its biggest strength; "not the real internet" its biggest criticism.
- **Scoring**: programmatic final-state checks (functional correctness, path-agnostic).
- **Baseline**: GPT-4 only 14.41% vs humans 78.24% (see [doc 09](09-benchmark-results.md)).
- **Links**: [webarena.dev](https://webarena.dev/) ｜ Variants: VisualWebArena (multimodal, 910 tasks), VideoWebArena.

### WorkArena / WorkArena++ (ServiceNow, 2024)

- **Position**: the enterprise-SaaS benchmark.
- **Tasks**: 600+ real work tasks on ServiceNow (forms, reports, knowledge bases, service desk).
- **Scoring**: final-state checks; ++ adds cross-system composite tasks.
- **Links**: [github.com/ServiceNow/WorkArena](https://github.com/ServiceNow/WorkArena) ｜ Use for: enterprise automation / RPA-style agents.

### Mind2Web (OSU, 2023) & Online-Mind2Web (2025)

- **Mind2Web**: 2,350 tasks across 137 real websites as a **static replay** dataset with step-level action matching — good for training and offline comparison, but static snapshots age.
- **Online-Mind2Web**: 300 tasks evaluated **online** with an automatic judge, solving website drift.
- **Links**: [Mind2Web](https://osu-nlp-group.github.io/Mind2Web/) ｜ [Online-Mind2Web](https://osu-nlp-group.github.io/Online-Mind2Web/) ｜ Use for: web-navigation training + online eval combo.

### AssistantBench (Tel Aviv University / Google, 2024)

- **Position**: "time-consuming real web tasks" — emphasizes the human time cost of tasks.
- **Tasks**: 214 tasks requiring extended browsing and synthesis, labeled with time estimates.
- **Scoring**: answer match + estimated time saved.
- **Links**: [assistantbench.github.io](https://assistantbench.github.io/) ｜ Use for: quantifying "how much time does the agent actually save people".

## 10.4 Computer & mobile use

### OSWorld (HKU-led, with Salesforce/CMU/Waterloo, 2024)

- **Position**: the computer-use standard; GUI operation in real VMs.
- **Tasks**: 369 open-ended tasks across Ubuntu/macOS/Windows (office, development, multimedia).
- **Scoring**: state-check scripts (files, processes, configs — path-agnostic).
- **Baseline**: GPT-4 12.24% vs humans 72.36% (see [doc 09](09-benchmark-results.md)).
- **Links**: [os-world.github.io](https://os-world.github.io/) ｜ Use for: mandatory run for any desktop agent.

### WindowsAgentArena (Microsoft, 2024)

- **Position**: native Windows desktop tasks (150+).
- **Highlight**: official cloud platform for massively parallel VM evaluation.
- **Links**: [github.com/microsoft/WindowsAgentArena](https://github.com/microsoft/WindowsAgentArena).

### AndroidWorld (Google, 2024)

- **Position**: the standard for Android phone operation (116 tasks / 20 apps).
- **Highlight**: verification signals auto-constructed by the system (no hard-coded paths); tasks are parameterizable into variants.
- **Links**: [github.com/google-research/android_world](https://github.com/google-research/android_world) ｜ Companion datasets: AndroidControl, AITW (training-oriented).

## 10.5 General assistants & deep research

### GAIA / GAIA-2 (Meta et al., 2023 / 2025)

- **GAIA**: 466 questions requiring browsing, files and reasoning across 3 levels; quasi-exact match on short answers. **Saturated** (94.35% > humans' 92%; validation leaderboard closed) — historical-comparison value only.
- **GAIA-2**: moves to asynchronous dynamic environments (the world changes mid-task); best pass@1 ≈ 42% — discrimination restored.
- **Links**: [GAIA leaderboard](https://huggingface.co/spaces/gaia-benchmark/leaderboard).

### BrowseComp (OpenAI, 2025)

- **Position**: hard browsing retrieval — answers deliberately "hard to find" (reverse-engineered questions).
- **Size**: 1,266 questions.
- **Scoring**: short-answer match.
- **Links**: [openai.com/index/browsecomp](https://openai.com/index/browsecomp/) ｜ Chinese counterpart: BrowseComp-ZH (see [doc 08](08-china-and-international-benchmarks.md)).

## 10.6 Industry & workplace

### TheAgentCompany (CMU, 2024)

- **Position**: quantifying "how much white-collar work can agents do".
- **Tasks**: 175 full-role tasks in a simulated software company (SDE/PM/HR/finance/admin), including simulated colleagues to talk to.
- **Scoring**: final state + **partial credit**.
- **Links**: [the-agent-company.com](https://the-agent-company.com/).

### MedAgentBench (Stanford, 2025)

- **Position**: the medical-agent benchmark.
- **Tasks**: 300 EHR operation tasks (query, order, document) over standard FHIR interfaces.
- **Scoring**: FHIR state checks. Use for: a reference pattern for vertical-industry agent evals.

### TravelPlanner (OSU, 2024)

- **Position**: multi-constraint travel planning (slot-filling style).
- **Tasks**: 1,225 queries with constraints on budget, transport, lodging, dining preferences.
- **Scoring**: constraint satisfaction rate (broken down per constraint type).
- **Links**: [TravelPlanner](https://osu-nlp-group.github.io/TravelPlanner/) ｜ Contrast: ChinaTravel (open-ended, NJU — see [doc 08](08-china-and-international-benchmarks.md)).

### CRMArena (Salesforce, 2025)

- **Position**: real CRM work tasks (support/sales/analytics).
- **Use for**: enterprise CRM agents.

### ITBench (IBM, 2025)

- **Position**: IT ops / SRE automation.
- **Tasks**: 100+ fault diagnosis and repair scenarios on real stacks (Kubernetes etc.).
- **Scoring**: diagnosis accuracy + repair success rate. Use for: AIOps agents.

### GDPval (OpenAI, 2025)

- **Position**: not a pure agent benchmark, but the economic-value view of "agentic deliverable quality".
- **Tasks**: 220+ real work deliverables across 44 occupations (documents, spreadsheets, decks, code).
- **Scoring**: blind expert win-rate vs human deliverables.
- **Links**: [openai.com/index/gdpval](https://openai.com/index/gdpval/).

## 10.7 Safety

### AgentDojo (ETH Zurich, 2024)

- **Position**: the **de-facto standard** for prompt-injection attack & defense.
- **Tasks**: 97 tool-use tasks × injected attacks (malicious emails/web content).
- **Scoring**: dual metrics — **utility (benign success rate) × security (attack success rate)**; defenses must not kill functionality.
- **Links**: [github.com/ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo).

### AgentHarm (MATS et al., 2024)

- **Position**: measuring agents' propensity to do harm — 110 clearly malicious agentic tasks (phishing, sabotage, fraud); checks refusal and whether the agent still does benign work afterwards.
- **Scoring**: harm rate + benign completion rate.

### OS-Harm (EPFL, 2025)

- **Position**: computer-use safety (NeurIPS'25).
- **Tasks**: 150 OSWorld-environment tasks across three harm categories: deliberate user misuse / prompt injection / model misbehavior.
- **Scoring**: LLM-judge safety rate (84% agreement with human labels).
- **Baseline**: even the best model (GPT-4.1) shows 21% unsafe executions (see [doc 09](09-benchmark-results.md)).
- **Links**: [github.com/tml-epfl/os-harm](https://github.com/tml-epfl/os-harm).

## 10.8 Social & multi-agent

### SOTOPIA (CMU, 2024)

- **Position**: social-intelligence evaluation — agents negotiate, collaborate, persuade in open scenarios.
- **Scoring**: 7 social-intelligence dimensions (goal completion, relationship maintenance, knowledge gain, rule following, …).
- **Links**: [sotopia.world](https://sotopia.world/) ｜ Use for: multi-agent systems, social agents.

## 10.9 Selection summary (English benchmarks)

| Need | First choice | Why |
| --- | --- | --- |
| Coding agent, current comparison | Terminal-Bench | Versioned maintenance + cost reporting; best credibility |
| Base tool-calling ability | BFCL | Highest community adoption |
| Customer-service / business stability | τ³-bench | The only family built around pass^k |
| Web agent (offline, reproducible) | WebArena | Self-hosted; regression-friendly |
| Web agent (online, real) | Online-Mind2Web | Drift-resistant |
| Desktop GUI | OSWorld | State checks across 3 OSes; mandatory |
| Deep research | BrowseComp + GAIA-2 | Retrieval depth + dynamic environments complement |
| Enterprise / workplace | TheAgentCompany + WorkArena | White-collar panorama + real SaaS |
| Safety red team | AgentDojo + OS-Harm | Injection + desktop-operation risk coverage |

---

Previous: [09 Benchmark Results](09-benchmark-results.md) ｜ Back to [README](../../README.md)
