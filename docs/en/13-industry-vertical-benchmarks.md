# 13 Agent Benchmarks by Industry Vertical

**English** | **[中文](../13-分行业Agent基准.md)**

> Structure inspired by [ReLE (chinese-llm-benchmark)](https://github.com/jeinlee1991/chinese-llm-benchmark)'s industry-organized leaderboards, but focused on **agent benchmarks**: grouped by vertical, graded by coverage, with build-your-own advice for the whitespace (echoing the landscape analysis in [doc 08 §8.5](08-china-and-international-benchmarks.md)).
>
> Coverage legend: 🟢 rich (3+ benchmarks) ｜ 🟡 sparse (1–2) ｜ 🔴 blank (none in the catalogue)

## 13.1 Software engineering & IT ops 🟢

| Segment | Benchmarks |
| --- | --- |
| Issue fixing | [SWE-bench family](https://www.swebench.com/) (⚠️ read with care), [Multi-SWE-bench](https://github.com/multi-swe-bench/multi-swe-bench) (ByteDance, multilingual), [SWE-PolyBench](https://github.com/amazon-science/swe-polybench) (Amazon) |
| Terminal / ops | [Terminal-Bench](https://www.tbench.ai/), [InterCode](https://github.com/princeton-nlp/intercode), ITBench (IBM, SRE) 🟡 |
| ML engineering | [MLE-bench](https://github.com/openai/mle-bench), MLGym (Meta), [MLAgentBench](https://github.com/snap-stanford/MLAgentBench) |
| Offense/defense | Cybench (Stanford), BountyBench |

**Take**: the most mature vertical; its 2026 lesson is the fragility of "tests as graders" (the SWE-bench wear-out story, see [doc 03](03-mainstream-benchmarks.md)).

## 13.2 Customer service, retail & e-commerce 🟢

| Benchmark | Scenario |
| --- | --- |
| [τ-bench / τ² / τ³](https://github.com/sierra-research/tau2-bench) (Sierra) | Retail / airline / telecom / banking support under written policies, with simulated users; pass^k |
| [WebShop](https://webshop-pnlp.github.io/) (Princeton) | Simulated e-commerce shopping decisions (early classic) |
| CRMArena (Salesforce) | CRM support/sales/analytics tasks |

**Take**: the only vertical built around reliability (pass^k). 🔴 **A Chinese-language policy-adherence benchmark is still missing** (τ-bench is English-only) — a high-value self-build for Chinese teams.

## 13.3 Medical & health 🟡

- MedAgentBench (Stanford, 2025): 300 EHR operation tasks, FHIR state checks.

**Take**: the only one in the catalogue. 🔴 No Chinese medical agent benchmark — privacy compliance and expert judging are the barriers; its FHIR sandbox pattern is a good template for self-builds.

## 13.4 Finance 🟡

- τ³-bench banking domain (Sierra, 2026): banking customer service; top pass^1 ≈ 55.2%;
- [DABstep](https://github.com/adyen/DABstep) (HF + Adyen): 450 multi-step data-analysis tasks in financial contexts.

**Take**: no dedicated finance-agent benchmark (research, risk control, compliance review) yet 🔴. Finance is fundamentally "policy adherence + dangerous-action interception" — a τ-bench-style policy-constrained design works well for self-builds.

## 13.5 Legal & government 🔴

- **Blank**: no dedicated benchmark in the catalogue. ReLE's legal board is static bar-exam QA (LLM eval), not an agent benchmark.

**Build advice**: contract/document retrieval + compliance review tasks; score primarily statute/citation grounding, with an LLM judge calibrated on a lawyer-labeled subset (method in [docs 04](04-methodology.md) / [11](11-judge-prompt-library.md)).

## 13.6 Education 🔴

- **Blank**: ReLE has education boards (gaokao questions) but they are static LLM evals; no tutoring/grading/Q&A agent benchmark exists yet.

**Build advice**: multi-turn tutoring trajectories resist automatic scoring — decompose tasks, use partial credit, and judge "teaching effectiveness" semantically (not answer correctness).

## 13.7 Travel & local life 🟢

| Benchmark | Style |
| --- | --- |
| [ChinaTravel](https://sh-jj.github.io/ChinaTravel/) (NJU LAMDA + Huawei, ICLR'26) | **Open-ended** Chinese queries, compositional-constraint DSL checks, 10-city sandbox |
| [TravelPlanner](https://osu-nlp-group.github.io/TravelPlanner/) (OSU) | **Slot-filling** English queries, 1,225 items, constraint satisfaction rate |

**Take**: one Chinese + one international, one open-ended + one slot-filling — a natural methodological control group (both reach the same conclusion: compositional constraints are a hard weakness of LLM agents).

## 13.8 Office & general workplace 🟢

- [TheAgentCompany](https://the-agent-company.com/) (CMU): 175 full-role tasks in a simulated company, partial credit;
- [GDPval](https://openai.com/index/gdpval/) (OpenAI): real deliverables across 44 occupations, expert blind judging;
- [WorkArena](https://github.com/ServiceNow/WorkArena) (ServiceNow): 600+ enterprise SaaS tasks;
- [xbench-Profession](https://xbench.org/profession/hr) (HongShan): recruiting / marketing workflows with economic-value anchoring.

## 13.9 Scientific research & data analysis 🟢

- AI R&D: PaperBench (OpenAI, paper reproduction), RE-Bench / HCAST (METR, human-time comparison), MLGym (Meta);
- Scientific discovery: [ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench) (OSU);
- Data analysis: [DABstep](https://github.com/adyen/DABstep), [InfiAgent-DABench](https://github.com/InfiAgent/InfiAgent) (Tsinghua), [Spider 2.0](https://spider2-sql.github.io/) (Yale, enterprise text2SQL).

## 13.10 Safety & red teaming 🟢

| Dimension | Benchmarks |
| --- | --- |
| Prompt injection | [AgentDojo](https://github.com/ethz-spylab/agentdojo) (ETH, de-facto standard), InjecAgent |
| Desktop / operation safety | [OS-Harm](https://github.com/tml-epfl/os-harm) (EPFL), [RiOSWorld](https://github.com/yjyddq/RiOSWorld) (Chinese team, 492 tasks) |
| Misuse propensity | AgentHarm (MATS) |
| Backdoor / supply chain | BadAgent (Tsinghua), ToolSword (ZJU) |
| Live offense/defense | Cybench, BountyBench (Stanford) |

## 13.11 Personal assistants & end devices 🟢

- General assistants: [GAIA / GAIA-2](https://huggingface.co/spaces/gaia-benchmark/leaderboard) (Meta), [AppWorld](https://github.com/StonyBrookNLP/appworld) (everyday-app ecosystem), [AssistantBench](https://assistantbench.github.io/), Vending-Bench (long-horizon business);
- Mobile: [AndroidWorld](https://github.com/google-research/android_world) (Google), [AndroidLab](https://github.com/THUDM/Android-Lab) (Tsinghua), [Mobile-Bench](https://github.com/XiaoMi/MobileBench) (Xiaomi/Beihang), AndroidControl, AITW.

## 13.12 Marketing & recruiting 🟡

- [xbench-Profession](https://xbench.org/profession/hr) (HongShan): marketing (50 advertiser briefs × 836 candidate KOLs) and recruiting (50 real headhunting tasks), with tasks continuously collected from live business flows.

## 13.13 Whitespace industries & build advice (our TODO list, borrowing ReLE's TODO mechanism)

| Industry | Status | Why it's hard | Build advice |
| --- | --- | --- | --- |
| Legal & government | 🔴 | Compliance semantics need expert judges | Statute grounding first; LLM judge calibrated on lawyer-labeled set |
| Education | 🔴 | Long tutoring trajectories resist auto-grading | Task decomposition + partial credit + semantic "teaching effectiveness" |
| Medical (Chinese) | 🔴 | Data privacy + professional bar | Synthetic records + FHIR sandbox (mirror MedAgentBench) |
| Finance | 🔴 | Risk appetite & compliance | Policy constraints + dangerous-action interception (mirror τ-bench) |
| Chinese customer service | 🔴 | τ-bench is English-only | Chinese policy docs + LLM-simulated Chinese users + final-DB checks |
| Manufacturing / supply chain | 🔴 | Environments hard to simulate | Start with retrieval + report tasks; skip full workflows initially |

> Pattern: the whitespace industries share not "no demand" but "hard-to-simulate environments + expert-dependent grading" — per the methodology in [doc 04](04-methodology.md), start with small tasks whose end states are automatically verifiable, and every vertical can grow its own τ-bench.

---

Previous: [10 International Benchmarks](10-international-benchmarks.md) ｜ Back to [README](../../README.md)
