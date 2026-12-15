# 07 References

**English** | **[中文](../07-参考资料.md)**

> **Freshness policy**: methodology and commentary sources are all from **2026 or later**; benchmarks' original papers are tagged by their release year (historical record), with their current status re-verified against 2026 sources. Accessed 2026-12-15.
> For a month-by-month 2026 timeline see [doc 14](14-2026-timeline.md).

## Surveys

- [Large language model agent evaluation and benchmarking: a systematic survey, meta-taxonomy, and critical research roadmap](https://link.springer.com/article/10.1007/s10462-026-11678-4) — Springer AI Review, 2026-09. Systematic review of 259 primary studies; proposes the "dependent-step test" and a capability–scoring–environment meta-taxonomy; identifies the contamination / non-determinism / cost trilemma (0/17 benchmarks report standardized run cost).
- [From benchmarks to deployment: a comprehensive review of agentic AI evaluation](https://link.springer.com/article/10.1007/s10462-026-11571-0) — Springer AI Review, 2026-04. Analyzes 15 benchmarks including AgentBench and WebArena; concludes that evaluation methodology — not model capability — is the primary bottleneck for reliable deployment.
- [Can LLM-as-a-Judge Reliably Verify Rubrics in Agentic Scenarios? (RUVERBENCH)](https://aclanthology.org/2026.emnlp-main.2192.pdf) — EMNLP 2026. First benchmark for LLM-judge reliability in agentic rubric verification (2,458 instances); even frontier models show substantial noise; majority voting helps with diminishing returns.

## Engineering guides

- [Demystifying evals for AI agents — Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) — Grader taxonomy (deterministic/model/human), task-quality checklist (unambiguous, reference solutions), environment isolation, partial credit, "pass@100 = 0% → check the task first".
- [How to evaluate agent traces — Langfuse](https://langfuse.com/blog/2026-12-08-how-to-evaluate-agent-traces) — Dual-track trace evaluation: code checks (loops, tool appropriateness) + LLM judges (grounding, false completion, goal completion).
- [How to evaluate your agent with trajectory evaluations — LangChain Docs](https://docs.langchain.com/langsmith/trajectory-evals) — Trade-offs between trajectory matching and LLM-as-judge trajectory evals.
- [LLM Evaluation Framework: Trajectories vs. Outputs — LangChain](https://www.langchain.com/resources/llm-evaluation-framework) — Judge reliability as a design constraint: position bias, verbosity bias, drift, and mitigations.
- [AI Agent Benchmarks vs Production Evals (2026) — Agnost](https://agnost.ai/blog/ai-agent-benchmarks-vs-production-evals/) — The full SWE-bench decay story (Verified deprecated, Pro ~30% defective), τ-bench / pass^k explained, benchmarks-vs-production-evals comparison.
- [Agent evaluation metrics and AI agent benchmarks — evalshift](https://www.evalshift.dev/blog/agent-evaluation-metrics) — Per-benchmark metrics and status verified item-by-item as of 2026-11 (τ³-bench, GAIA saturation at 94.35%, Terminal-Bench versioning).
- [Benchmark Landscape (2026) — MenuAgentic](https://menuagentic.com/deep-dives/evaluating-agents/benchmark-landscape-2026/) — Annual survey of the benchmark landscape.
- [AutomationBench 1.5: Methodology and Findings — Zapier](https://zapier.com/blog/behind-the-scenes-automationbench-1-5/) (2026-12) — Design details of pass^5 as headline metric + efficiency-adjusted mastery.
- [Shoring up the AutomationBench benchmark — Amazon Science](https://www.amazon.science/blog/shoring-up-the-automationbench-benchmark) (2026-12) — Large-scale defect auditing (32k executions): 40% defective tasks; first-class harness effects on scores.
- [PSIVal — Meta](https://research.meta.ai/blog/psival) (2026-12) — Long-horizon personal-assistant eval design: the utility bar also accounts for safety/privacy/authority.
- [Cooperation Bench — Scale Labs](https://labs.scale.com/blog/cooperation-bench) (2026-12) — Dynamic multi-party environment design: correct answers change mid-task, never-do penalties, 25 open-sourced tasks.
- [AA-CalendarBench — Artificial Analysis](https://artificialanalysis.ai/articles/aa-calendarbench) (2026-12) — Evidence that "consistency separates models more than average score".
- [FrontierCS 2 — BAIR](https://bair.berkeley.edu/blog/2026/12/02/fcs2/) (2026-12) — The deliberately strict "beat the authors on every held-out metric" criterion.
- [QualsBench — Quadrillion](https://quadrillion.ai/blog/qualsbench) (2026-12) ｜ [CoworkerBench — Mercor](https://www.mercor.com/blog/coworkerbench/) (2026-12) ｜ [Horizon-SRE — Ocular](https://www.useocular.com/blog/introducing-horizon-sre) (2026-11).

## Official benchmark resources

- SWE-bench: [swebench.com](https://www.swebench.com/) (Verified / Multimodal / Multilingual / Pro leaderboards)
- τ-bench / τ²-bench: [github.com/sierra-research/tau2-bench](https://github.com/sierra-research/tau2-bench)
- GAIA / GAIA-2: [huggingface.co/spaces/gaia-benchmark](https://huggingface.co/spaces/gaia-benchmark/leaderboard)
- WebArena: [webarena.dev](https://webarena.dev/)
- OSWorld: [os-world.github.io](https://os-world.github.io/)
- Terminal-Bench: [tbench.ai](https://www.tbench.ai/)
- AgentBench: [github.com/THUDM/AgentBench](https://github.com/THUDM/AgentBench)
- AgentDojo: [github.com/ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo)
- BrowseComp: [openai.com/index/browsecomp](https://openai.com/index/browsecomp/)

## Official resources from Chinese teams (see [doc 08](08-china-and-international-benchmarks.md))

- THUDM family: [AgentBench](https://github.com/THUDM/AgentBench) ｜ [ToolBench](https://github.com/OpenBMB/ToolBench) ｜ [AndroidLab](https://github.com/THUDM/Android-Lab)
- Shanghai AI Lab family: [T-Eval](https://github.com/open-compass/T-Eval) ｜ [GTA](https://github.com/open-compass/GTA) ｜ [MMBench-GUI](https://github.com/open-compass/MMBench-GUI)
- Retrieval / deep search: [BrowseComp-ZH](https://github.com/PALIN2018/BrowseComp-ZH) ｜ [xbench](https://xbench.org/) ｜ [WideSearch](https://github.com/ByteDance-Seed/WideSearch) ｜ [DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench) ｜ [WebVoyager](https://github.com/MinorJerry/WebVoyager) ｜ [WebCanvas](https://github.com/iMeanAI/WebCanvas)
- Others: [API-Bank (Alibaba)](https://github.com/AlibabaResearch/DAMO-ConvAI) ｜ [Seal-Tools (Fudan)](https://github.com/fairyshine/Seal-Tools) ｜ [Multi-SWE-bench (ByteDance)](https://github.com/multi-swe-bench/multi-swe-bench) ｜ [Mobile-Bench (Xiaomi)](https://github.com/XiaoMi/MobileBench) ｜ [ChinaTravel (NJU LAMDA)](https://sh-jj.github.io/ChinaTravel/) ｜ [RiOSWorld](https://github.com/yjyddq/RiOSWorld) ｜ [InfiAgent-DABench (THU)](https://github.com/InfiAgent/InfiAgent)

## Chinese LLM leaderboards & data resources

- [chinese-llm-benchmark (ReLE)](https://github.com/jeinlee1991/chinese-llm-benchmark) — by NoneLinear; the most frequently updated Chinese-LLM leaderboard: 428+ models, 7 domains, ~300 dimensions, weekly updates; [ReLE tech report (arXiv)](https://www.arxiv.org/abs/2601.17399)
  - Agent boards: [agent & tool use (TAU+BFCL-V3)](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/agent与工具调用.md) ｜ [TAU](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/TAU.md) ｜ [BFCL-V3](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/BFCL-V3.md)
  - Coding boards: [livecodebench](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/livecodebench.md) ｜ [Terminal-Bench-2.0](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/Terminal-Bench-2.0.md)
  - Notable data assets: **2M+ model-defect library** (for community analysis), [weekly new-model tracker](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/每周最新模型.md), [hot50 eval-repo list](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/GitHub热门评测repo.md), [LMArena + AA composite](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/LMArena+AA.md)
- Other Chinese comprehensive leaderboards: [SuperCLUE](https://github.com/CLUEbenchmark/SuperCLUE) ｜ [OpenCompass](https://github.com/open-compass/opencompass) (Shanghai AI Lab)

## Tool documentation

- [LangSmith](https://docs.smith.langchain.com/) ｜ [Langfuse](https://langfuse.com/docs) ｜ [Inspect AI](https://inspect.aisi.org.uk/) ｜ [OpenAI Evals](https://github.com/openai/evals) ｜ [DeepEval](https://deepeval.com/docs) ｜ [Promptfoo](https://promptfoo.dev/docs) ｜ [RAGAS](https://docs.ragas.io/)

---

Previous: [06 Challenges & Best Practices](06-challenges-and-best-practices.md) ｜ Back to [README](../../README.md)
