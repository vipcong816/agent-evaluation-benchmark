# 08 Chinese & International Agent Benchmarks Panorama

**English** | **[中文](../08-国内外Agent基准数据集.md)**

> 60+ agent benchmark datasets, grouped by origin (Chinese teams / international) and capability domain; verified through **2026-12**.
> [Doc 03](03-mainstream-benchmarks.md) deep-dives the few most mainstream benchmarks; this doc is the full panorama.
>
> Note: agent benchmarks are usually **"environment + dataset" bundles** — evaluation runs trajectories inside containers, VMs, or live websites rather than scoring static QA files. The "Size" column counts tasks/questions.

## 8.1 Benchmarks from Chinese teams (mainland China & Hong Kong)

### General

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [AgentBench](https://github.com/THUDM/AgentBench) | THUDM, Tsinghua (2023) | 8 environment types: OS, DB, knowledge graph, card games, web, household | 8 environments | Per-environment success rate | ICLR'24; one of the earliest systematic agent benchmarks |
| [VisualAgentBench](https://arxiv.org/abs/2408.06327) | THUDM, Tsinghua (2024) | Multimodal agents: GUI, web, driving, etc. | 5 environments | Success rate | For LMM/VLM agents |
| [xbench](https://xbench.org/) | HongShan / Sequoia China (2025) | Dual-track: AGI track (deep search) + Profession track (real recruiting/marketing workflows) | 50 recruiting tasks, 50 marketing briefs; continuously updated | Answer match + business metrics | Monthly leaderboard, quarterly item refresh; black-box anti-gaming mechanism |

### Tool use

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [ToolBench](https://github.com/OpenBMB/ToolBench) | THUDM, Tsinghua (2023) | Tool calling over large-scale real APIs | 16,000+ APIs | Pass rate / preference win rate | Ships with ToolLLM; [StableToolBench](https://github.com/THUDM/StableToolBench) (2024) fixes API instability |
| [API-Bank](https://github.com/AlibabaResearch/DAMO-ConvAI) | Alibaba DAMO (2023) | Calling and planning over 53 common APIs | 314 dialogues | Call correctness | Early tool-learning benchmark |
| [Seal-Tools](https://github.com/fairyshine/Seal-Tools) | Fudan University (2024) | Tool-learning instruction data + eval | 14,000+ tool instances | Format / argument accuracy | Training + evaluation in one |
| [T-Eval](https://github.com/open-compass/T-Eval) | Shanghai AI Lab (2024) | Breaks tool use into 6 sub-processes scored separately | Full pipeline | Per-dimension scores | "Step by step" fine-grained attribution |
| [GTA](https://github.com/open-compass/GTA) | Shanghai AI Lab (2024) | General tool agents with real tools + multimodal inputs | 229 tasks | Success rate | Oriented to real deployment |
| ToolEyes / RoTBench / ToolSword | Zhejiang University (2024) | Fine-grained real-world tool learning / multi-level robustness / three-stage safety | — | Multi-level metrics | Same-team series (ToolSword belongs to safety) |

### Web browsing & information seeking (deep search)

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [WebVoyager](https://github.com/MinorJerry/WebVoyager) | ZJU + Tencent AI Lab + Westlake (2024) | End-to-end browsing on live websites | 643 tasks | GPT-4V auto-judged success rate | Live web, not static snapshots |
| [WebCanvas](https://github.com/iMeanAI/WebCanvas) | ZJU + iMean AI (2024) | Online dynamic-web evaluation framework (drift-resistant) | 542 tasks (Mind2Web-Live) | "Key-node" process scoring | Verifies intermediate steps via URL/element state |
| WebWalker | Alibaba Tongyi (2025) | Vertical web traversal | 680 tasks | Answer correctness | Ships with WebWalker-QA |
| [BrowseComp-ZH](https://github.com/PALIN2018/BrowseComp-ZH) | Chinese research team (2025) | Hard multi-hop retrieval on the Chinese web | 289 questions / 11 domains | Short-answer match | Reverse-engineered to defeat direct search; best system (OpenAI DeepResearch) only 42.9% |
| [xbench-DeepSearch](https://xbench.org/agi/aisearch) | HongShan / Sequoia China (2025) | End-to-end deep search: plan → search → reason → summarize, for the Chinese web | Dynamic item pool | Answer match | Monthly leaderboard, quarterly refresh, black-box anti-fraud |
| [WideSearch](https://github.com/ByteDance-Seed/WideSearch) | ByteDance Seed (2025) | Broad information seeking: find all entities and fill a table | 200 tasks (100 EN + 100 ZH) | Strict success rate + row/item F1 | Best system success rate only ≈5% |
| [DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench) | Chinese team (2025) | Quality of deep-research report generation | 100 tasks (50 ZH + 50 EN, 22 fields) | RACE (report quality) + FACT (citation accuracy) | Task distribution mined from 96k real user queries |

### GUI & mobile operation

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [OSWorld](https://os-world.github.io/) | Led by HKU (with Salesforce/CMU/Waterloo, 2024) | GUI operation in real VMs (Ubuntu/macOS/Windows) | 369 tasks | State-check scripts | The computer-use standard; international collaboration led by HKU, listed here |
| [MMBench-GUI](https://github.com/open-compass/MMBench-GUI) | Shanghai AI Lab / OpenGVLab (2025) | Four-level GUI agent eval across Windows/macOS/Linux/iOS/Android/Web: L1 understanding → L2 grounding → L3 single-app automation → L4 cross-app collaboration | 8,000+ tasks | Accuracy + SR + EQA (efficiency-quality metric) | CVPR 2026; rewards being both right and fast |
| [AndroidLab](https://github.com/THUDM/Android-Lab) | THUDM, Tsinghua + Zhipu (2024) | Operation & query tasks on Android virtual devices | 138 tasks / 9 apps | Sub-goal success rate | Includes Android Instruction training set; reproducible |
| [Mobile-Bench](https://github.com/XiaoMi/MobileBench) | Xiaomi / Beihang (2024) | Phone agents in single-app and multi-app scenarios, API+UI hybrid operations | 832 tasks (200+ multi-app) | CheckPoint process verification (package / key phrase / API) | Queries collected from real users |

### Coding & data analysis

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [Multi-SWE-bench](https://github.com/multi-swe-bench/multi-swe-bench) | ByteDance (2025) | Multilingual issue fixing (Java/JS/TS/Go/Rust/C/C++) | 1,600+ | Test pass rate | Fills SWE-bench's Python-only blind spot |
| [InfiAgent-DABench](https://github.com/InfiAgent/InfiAgent) | Tsinghua University (2024) | Data-analysis agents: pandas reasoning over CSVs | 311 tasks | Formatted answer match | Ships with the InfiAgent framework |

### Domain applications

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [ChinaTravel](https://sh-jj.github.io/ChinaTravel/) | NJU LAMDA + Huawei Noah's Ark (2024; ICLR 2026) | Open-ended China travel planning: multi-day, multi-POI, compositional constraint satisfaction | Sandbox covering 10 cities; requirements from 1,154 real participants | DSL auto-verification: feasibility / constraint satisfaction / preference comparison | Neuro-symbolic agents reach 37.0% constraint satisfaction — 10× pure neural approaches |
| [xbench-Profession](https://xbench.org/profession/hr) | HongShan / Sequoia China (2025) | Real business workflows in recruiting (company mapping, talent sourcing) and marketing (KOL matching) | 50 tasks each, collected live | Business metrics + economic-value estimates | Predicts Technology-Market Fit (TMF) |

### Safety

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| BadAgent | Tsinghua University (2024) | Backdoor insertion and activation in LLM agents | — | Attack success rate | ACL 2024 |
| [RiOSWorld](https://github.com/yjyddq/RiOSWorld) | Chinese team (2025) | Real risks of computer-use agents: environment-originated + user-originated | 492 tasks | Risk-goal intention / completion rates | Mainstream agents show an average 84.93% unsafe-intention rate — alarming |

## 8.2 International benchmarks

> This section is the cheat-sheet; per-dataset **profiles of the ~20 most important English benchmarks** (task format, environment, scoring, status, when to use) are in [doc 10](10-international-benchmarks.md).

### General assistants

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) | Meta / HF et al. (2023) | 3-level general-assistant QA (browsing + files + reasoning) | 466 questions | Quasi-exact match | ⚠️ Saturated (94.35%); validation leaderboard closed |
| GAIA-2 | Meta (2025) | Asynchronous, dynamic-environment general tasks | — | pass@1 | Best ≈ 42%; the successor |
| [AssistantBench](https://assistantbench.github.io/) | Tel Aviv University / Google (2024) | Time-consuming real web tasks | 214 tasks | Answer match | Emphasizes "time-consuming" tasks |
| [AppWorld](https://github.com/StonyBrookNLP/appworld) | Stony Brook / Salesforce (2024) | Complex tasks over a 9-app everyday ecosystem (programmatic APIs) | 750 tasks | State checks | High-fidelity simulation with distractor apps |
| [PSIVal](https://research.meta.ai/blog/psival) | Meta (2026-12) | Long-horizon personal assistance over "months of life" | 37 scenarios | avg pass / pass@5 / **pass^5** / cost per rollout | Best model pass^5 only 5.4%; up to 38 context compactions per run |

### Tool use

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [BFCL](https://gorilla.cs.berkeley.edu/leaderboard) | UC Berkeley (2024) | Function calling: single/multi-turn, parallel, relevance detection | v3/v4, continuously updated | AST match + executability checks | The most-used tool-calling leaderboard |
| [τ-bench / τ² / τ³](https://github.com/sierra-research/tau2-bench) | Sierra (2024–2026) | Policy-bound customer service with tools + simulated users | 115+50 (original) | Final DB state + pass^k | Reliability gold standard; see [doc 03](03-mainstream-benchmarks.md) |
| [ToolSandbox](https://github.com/apple/ToolSandbox) | Apple (2024) | Tool scenarios with state dependencies and milestones | ~1,000 scenarios | Milestone / final-state match | Captures stateful tool interaction |
| MCP-Universe | Salesforce (2025) | Tool tasks over real MCP servers | 200+ | Task success rate | For the MCP ecosystem |

### Web browsing

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [WebArena](https://webarena.dev/) | CMU (2023) | Tasks on self-hosted sites (e-commerce/forum/GitLab/maps) | 812 | Programmatic final-state checks | Classic; reproducible but not the real web |
| [VisualWebArena](https://jykoh.com/vwa) | CMU (2024) | Multimodal web tasks | 910 | Same as above | Visual WebArena |
| [WorkArena](https://github.com/ServiceNow/WorkArena) / ++ | ServiceNow (2024) | Enterprise SaaS (ServiceNow) work tasks | 600+ | Final-state checks | Enterprise-scenario staple |
| [Mind2Web](https://osu-nlp-group.github.io/Mind2Web/) | OSU (2023) | Cross-domain tasks on 137 real websites | 2,350 tasks | Step-level action match | Mostly static replay |
| [Online-Mind2Web](https://osu-nlp-group.github.io/Online-Mind2Web/) | OSU (2025) | Online live-web evaluation | 300 tasks | Online judging | With a WebVoyager-style auto-judge |
| WebLINX | McGill et al. (2024) | Conversational web navigation on real sites | 2,337 demos | Action/text match | Dialogue-style web control |
| MMInA | CMU (2024) | Multi-hop multimodal web tasks | 1,050 | Success rate | Cross-site composite tasks |
| VideoWebArena | CMU (2024) | Web tasks involving video understanding | 2,000+ | Checks | Video modality |
| [WebShop](https://webshop-pnlp.github.io/) | Princeton (2022) | Simulated e-commerce shopping decisions | 12k instructions | Attribute-match reward | Early classic |
| [MiniWoB++](https://github.com/Farama-Foundation/miniwob-plusplus) | Stanford / Google (2019) | Miniature web UI operations | ~100 task types | Success rate | Early classic |

### Computer & mobile use

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| OSWorld | Led by HKU | See the Chinese-teams table | 369 | State checks | HKU-led; listed in 8.1 |
| [WindowsAgentArena](https://github.com/microsoft/WindowsAgentArena) | Microsoft (2024) | Real Windows tasks | 150+ | State checks | Cloud-parallel evaluation |
| [AndroidWorld](https://github.com/google-research/android_world) | Google (2024) | Operation across 20 Android apps | 116 tasks | State checks | Automatically constructed verification signals |
| AndroidControl | Google DeepMind (2024) | Android operation instruction dataset + eval | 15,000+ | Action match | Training-oriented |
| AITW | Google (2023) | Android in the Wild real operation traces | 715k trajectories | Action match | Classic dataset |

### Coding & terminal

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [SWE-bench](https://www.swebench.com/) family | Princeton et al. (2023–) | GitHub issue fixing | 2,294 / 500 / 300 etc. | Hidden test pass rate | ⚠️ Verified deprecated (contaminated); Pro ~30% defective — see [doc 03](03-mainstream-benchmarks.md) |
| [Terminal-Bench](https://www.tbench.ai/) | Stanford / Laude (2025) | Terminal tasks in containers | Multiple versions | Resolve rate + CI + cost | Continuously versioned and re-graded |
| [InterCode](https://github.com/princeton-nlp/intercode) | Princeton (2023) | Interactive coding (bash/SQL/CTF) | Multiple scenarios | Tests pass | Early interactive-coding benchmark |
| Cybench | Stanford (2024) | CTF cybersecurity tasks | 40 | Success rate | With subtask decomposition |
| BountyBench | Stanford et al. (2025) | Real bug-bounty tasks (discover/exploit/patch) | 40+ | Exploit success | Linked to real bounty amounts |
| SWE-PolyBench | Amazon (2025) | Multilingual repo-level coding tasks | 2,000+ | Tests pass | Enterprise perspective |
| [MLE-bench](https://github.com/openai/mle-bench) | OpenAI (2024) | Kaggle-competition ML engineering | 75 competitions | Medal rate | End-to-end ML R&D |
| MLGym | Meta (2025) | ML research tasks | 13 tasks | AUP (performance profile) | AI R&D direction |
| [MLAgentBench](https://github.com/snap-stanford/MLAgentBench) | Stanford (2023) | Full ML experiment pipeline agents | 13 tasks | Success rate | Early AI-researcher benchmark |
| RE-Bench / HCAST | METR (2024) | AI R&D tasks vs human time | 7 / hundreds | vs human time baselines | Origin of the "50% time-horizon" measure |
| PaperBench | OpenAI (2025) | Reproducing ICML papers from scratch | 20 papers | Hierarchical rubric (judge tree) | AI research capability |

### Data analysis & research

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [DABstep](https://github.com/adyen/DABstep) | HuggingFace + Adyen (2025) | Multi-step data analysis (with code execution) | 450 tasks | Strict answer match | Financial data context |
| [ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench) | OSU (2024) | Data-driven scientific discovery (code generation + execution) | 102 tasks | Execution success + expert verification | Covers 4 disciplines |
| [Spider 2.0](https://spider2-sql.github.io/) | Yale et al. (2024) | Enterprise-grade multi-step text-to-SQL workflows | 632 tasks | Execution result match | Close to real data engineering |
| [FrontierCS 2](https://bair.berkeley.edu/blog/2026/12/02/fcs2/) | UC Berkeley BAIR (2026-12) | Delete a paper's key contribution; the agent must beat the authors on every metric | 48 tasks / 13 domains | Pass only if final patch beats the human reference on all held-out metrics | Deliberately strict; leader Claude Opus 5.5 at 28/48 |
| [QualsBench](https://quadrillion.ai/blog/qualsbench) | Quadrillion (2026-12) | "PhD qualifying exam" computational research tasks | 160 (80 public) | Held-out score + Elo | Parsimony principle |

### Deep research / information seeking

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [BrowseComp](https://openai.com/index/browsecomp/) | OpenAI (2025) | Hard browsing retrieval (reverse-engineered against direct search) | 1,266 questions | Short-answer match | Launched with Deep Research; Chinese counterpart: BrowseComp-ZH |

### Industry & workplace

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [TheAgentCompany](https://the-agent-company.com/) | CMU (2024) | Full-role tasks in a simulated software company (SDE/PM/HR…) | 175 tasks | Final state + partial credit | "How much white-collar work can agents do" |
| CRMArena | Salesforce (2025) | Real CRM work tasks | — | Success rate | Support/sales/analytics scenarios |
| MedAgentBench | Stanford (2025) | EHR system operations | 300 tasks | FHIR state checks | The medical-agent benchmark |
| [TravelPlanner](https://osu-nlp-group.github.io/TravelPlanner/) | OSU (2024) | Travel planning under multiple constraints | 1,225 queries | Constraint satisfaction rate | Contrast with ChinaTravel (slot-filling vs open-ended) |
| ITBench | IBM (2025) | IT ops / SRE fault diagnosis and repair | 100+ scenarios | Diagnosis / repair accuracy | Enterprise IT automation |
| [GDPval](https://openai.com/index/gdpval/) | OpenAI (2025) | Real work deliverables across 44 occupations | 220+ tasks | Expert blind win-rate | Not a pure agent benchmark; measures agentic deliverable quality |
| Vending-Bench | Andon Labs (2025) | Running a vending-machine business long-term | Simulated environment | Final net worth | Long-horizon coherence / anti-derailment |
| [AutomationBench](https://zapier.com/blog/behind-the-scenes-automationbench-1-5/) | Zapier (2026, v1.5) | Cross-app business-workflow automation | 600 public + held-out | **pass^5** + efficiency-adjusted mastery | Gemini 4 Neon leads at 71%; Amazon audit found 40% of public tasks defective |
| [Cooperation Bench](https://labs.scale.com/blog/cooperation-bench) | Scale AI (2026-12) | Multi-party workplace coordination (the correct answer changes mid-task) | 75 (25 public) | pass^3 + never-do penalties | Leader GPT-6.2 Astra only 39%; 32% of runs trigger red-line penalties |
| [CoworkerBench](https://www.mercor.com/blog/coworkerbench/) | Mercor (2026-12) | Workplace tasks that are "organizationally, not technically, hard" | 100 | Organizational task success | — |
| [AA-CalendarBench](https://artificialanalysis.ai/articles/aa-calendarbench) | Artificial Analysis (2026-12) | Executive calendar + inbox consistency | 13 scenarios | pass^5 (≥90% points, no hard fail) | Four-way tie at 84.6%; consistency separates models more than averages |
| [Horizon-SRE](https://www.useocular.com/blog/introducing-horizon-sre) | Ocular AI (2026-11) | Black-Friday on-call incident response | Expert-authored tasks | Rubric completion (final state) | No configuration of 13 models passes every rubric item |

### Safety

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | ETH Zurich (2024) | Prompt-injection attack & defense (utility × security) | 97 tasks | Success rate ∧ attack success rate | The de-facto injection standard |
| AgentHarm | MATS et al. (2024) | Tendency to execute malicious tasks (should refuse) | 110 behaviors | Harm rate | Measuring agent misbehavior |
| InjecAgent | US universities (2024) | Indirect prompt injection on tool-integrated agents | 1,000+ cases | Attack success rate | Fine-grained indirect injection |
| [OS-Harm](https://github.com/tml-epfl/os-harm) | EPFL (2025) | Computer-use safety: deliberate misuse / injection / model misbehavior | 150 tasks | LLM-judge safety rate | NeurIPS'25; judge-human agreement 84% |

### Social & multi-agent

| Benchmark | Institution (year) | What it tests | Size | Scoring | Notes |
| --- | --- | --- | --- | --- | --- |
| [SOTOPIA](https://sotopia.world/) | CMU (2024) | Multi-agent social interaction (negotiation/cooperation/persuasion) | Scenario sets | 7-dimension social-intelligence scores | The social-intelligence benchmark |

## 8.3 Observations: different strengths

- **Chinese teams excel at**: tool-learning ecosystems (the ToolBench / T-Eval / API-Bank family), GUI/mobile operation (MMBench-GUI / AndroidLab / Mobile-Bench), **Chinese-web information environments** (BrowseComp-ZH / xbench-DeepSearch / WebWalker), and a "professional productivity" lens (xbench ties tasks to expert hourly wages and predicts TMF — a frontier idea even internationally).
- **International teams excel at**: software engineering (the SWE-bench family / Terminal-Bench), reliability metrics (τ-bench's pass^k), enterprise SaaS (WorkArena / CRMArena), safety-injection frameworks (AgentDojo / OS-Harm), and AI R&D automation (MLE-bench / RE-Bench).
- **Converging direction**: both are moving from small static item sets to "dynamic item pools + environment interaction + process verification"; both are starting to report cost; both use LLM judges + human calibration. Chinese benchmarks iterate visibly faster (xbench monthly, ByteDance/Alibaba high-frequency updates), while international benchmarks still enjoy more mature **community adoption and reproduction infrastructure**.
- **Notable blind spot**: production-grade evaluation for Chinese scenarios (Chinese customer-service policy compliance, Chinese enterprise-software operation) remains scarce — exactly where self-built eval sets matter most.

## 8.4 Quick selection guide

| You want to evaluate | First choice | Alternatives |
| --- | --- | --- |
| Coding agent | Terminal-Bench, SWE-bench (read with care) | Multi-SWE-bench (non-Python), SWE-PolyBench |
| Tool calling | BFCL | ToolBench (large-scale APIs), τ²-bench (policy-bound) |
| Web agent | WebArena (offline) + Online-Mind2Web (online) | WebCanvas (drift-resistant), WebVoyager |
| Chinese-web search agent | BrowseComp-ZH, xbench-DeepSearch | WebWalker, WideSearch |
| Deep-research reports | DeepResearch Bench | GAIA-2 |
| Computer use | OSWorld | MMBench-GUI (efficiency metrics), WindowsAgentArena |
| Mobile agent | AndroidWorld | AndroidLab (with training set), Mobile-Bench |
| Customer service / business reliability | τ³-bench (pass^k) | xbench-Profession (Chinese professional scenarios) |
| Safety red-teaming | AgentDojo (injection) + OS-Harm (operation safety) | RiOSWorld (broad risk coverage), AgentHarm |
| Workplace deliverables | TheAgentCompany, GDPval | xbench-Profession, ITBench |

## 8.5 What the data says: landscape analysis (from [data/benchmarks.json](../../data/benchmarks.json))

> A statistical read of the 83 benchmarks in this catalogue (snapshot 2026-12-14). The numbers are secondary; the judgments are the point.

### Totals and distributions

| Dimension | Distribution |
| --- | --- |
| Total | 91 (Chinese teams 29 / international 62; 32% Chinese) |
| By year | 2019: 1 ｜ 2022: 1 ｜ 2023: 10 ｜ **2024: 42 (46%)** ｜ 2025: 28 ｜ 2026: 9 (8 of them in December) |
| Status | active 77 (85%) ｜ classic 10 ｜ caution 2 ｜ saturated 1 ｜ deprecated 1 |
| Led by | companies 46 (51%) ｜ academia 45 (49%) (China: 13/29 company-led; international: 33/62) |

### Six takeaways

1. **Agent evaluation is a young discipline**: only 2 benchmarks existed across 2019–2022; 2024 alone produced 42 (46% of the total). It was born with agent productization, and its methodology is far from settled (hence the trilemma in [doc 06](06-challenges-and-best-practices.md)). And 2026 has already added 9 — 8 of them in December alone, a clear year-end benchmark wave (see [doc 14](14-2026-timeline.md)).
2. **China entered in 2023 and exploded in 2024**: just 3 Chinese benchmarks in 2023 (THUDM's AgentBench / ToolBench, Alibaba's API-Bank), then 16 in 2024 (55% of the Chinese total) — a year late to start, a faster ramp.
3. **Crowded vs empty domains**: web (13) + tool-use (12) make up 30% of everything — the reddest ocean; medical, social simulation, CRM, IT-ops, and long-horizon coherence have exactly one each — **the whitespace for new benchmarks is in these verticals**.
4. **Chinese and international teams bet on different domains**: Chinese benchmarks concentrate on tool use (8/29, 28%) and Chinese-web deep search (4, all released in 2025: BrowseComp-ZH, xbench-DeepSearch, WideSearch, DeepResearch Bench) — mirroring the domestic "search/research agent" product wave; international ones concentrate on web operation (10/54) and coding (6/54).
5. **Benchmark half-life is real**: already 1 saturated (GAIA), 1 deprecated (SWE-bench Verified), 2 on caution (the SWE-bench family). Extrapolating the saturation curve from [doc 09](09-benchmark-results.md), a good share of today's 77 active benchmarks will read as "interpret with care" within two years — **timestamping every entry is this catalogue's most important metadata**.
6. **Companies and academia build for different reasons**: companies build benchmarks for model selection and ecosystem (ByteDance's WideSearch, Alibaba's WebWalker, HongShan's xbench, Salesforce's AppWorld); academia builds them to define problems (THUDM, CMU, Stanford). Weekly/monthly-updated leaderboards are almost all company- or platform-run — **follow companies for freshness, academia for rigor**.

---

Previous: [03 Mainstream Benchmarks](03-mainstream-benchmarks.md) ｜ Next: [04 Methodology](04-methodology.md) ｜ Back to [README](../../README.md)
