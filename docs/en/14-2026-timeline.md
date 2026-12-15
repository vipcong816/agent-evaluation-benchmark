# 14 Agent Evaluation in 2026: A Timeline

**English** | **[中文](../14-2026评测大事记.md)**

> Only events that happened **in 2026** (releases, audits, surveys, deprecations), in month order, each with a source and why it matters. For the numbers see [doc 09](09-benchmark-results.md); for benchmark profiles see [docs 08](08-china-and-international-benchmarks.md)/[10](10-international-benchmarks.md).

## The year in events

| Date | Event | Why it matters |
| --- | --- | --- |
| 01-09 | Anthropic publishes [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | The year's most influential engineering guide: deterministic graders first, grade outcomes not paths, reference solutions, environment isolation |
| 01-26 | [ChinaTravel](https://sh-jj.github.io/ChinaTravel/) officially accepted at ICLR 2026 (NJU LAMDA + Huawei) | First Chinese-scenario agent benchmark at a top venue; neuro-symbolic 37.0% vs ~4% pure-neural sounds the alarm on compositional constraints |
| 02-03 | [ReLE tech report](https://www.arxiv.org/abs/2601.17399) + [media coverage](https://www.jiqizhixin.com/articles/2026-02-03) | Chinese-LLM evaluation at scale: 428 models, ~300 dimensions, a "70% cheaper" evaluation recipe |
| 02-23 | **OpenAI stops reporting SWE-bench Verified** | The benchmark event of the year: frontier models reproduce original fixes (contamination); 59.4% of audited problematic tasks had tests rejecting correct solutions |
| 04-08 | LangChain publishes [Trajectories vs Outputs](https://www.langchain.com/resources/llm-evaluation-framework) | "Judge reliability is a design constraint" becomes consensus: position bias, verbosity bias, drift must be handled explicitly |
| 04-24 | Springer review [From benchmarks to deployment](https://link.springer.com/article/10.1007/s10462-026-11571-0) | Across 15 major benchmarks: the bottleneck is evaluation methodology, not model capability |
| June | [MMBench-GUI](https://github.com/open-compass/MMBench-GUI) published at CVPR 2026 | First four-level (understanding → collaboration) GUI-agent hierarchy + the EQA efficiency metric, from Shanghai AI Lab |
| 07-08 | **OpenAI retracts its SWE-bench Pro recommendation** (~30% of tasks defective) | Less than half a year after recommending it — benchmark wear-out becomes a pattern, not an incident |
| During the year | [τ³-bench](https://github.com/sierra-research/tau2-bench) ships: banking domain + voice mode, 75+ task fixes | The reliability standard-bearer renews itself; banking top pass^1 is only 55.2% |
| 09-15 | Springer [systematic survey (259 studies)](https://link.springer.com/article/10.1007/s10462-026-11678-4) | Proposes the dependent-step test and the trilemma: 0 of 17 major benchmarks jointly control contamination / non-determinism / cost |
| Nov | [RUVERBENCH](https://aclanthology.org/2026.emnlp-main.2192.pdf) (EMNLP 2026) | First judge-reliability benchmark: even frontier models are noisy at rubric verification — judges themselves need evaluating |
| 11-14 | [evalshift metrics roundup](https://www.evalshift.dev/blog/agent-evaluation-metrics) | "Only the τ-bench family treats reliability as first-class" (at the time) — overturned a month later by the year-end benchmark wave |
| 11-30 | [Horizon-SRE](https://www.useocular.com/blog/introducing-horizon-sre) (Ocular) | Black-Friday on-call incident response: no configuration of 13 models passes every rubric item |
| 12-02 | [QualsBench](https://quadrillion.ai/blog/qualsbench) (Quadrillion) and [FrontierCS 2](https://bair.berkeley.edu/blog/2026/12/02/fcs2/) (BAIR) same-day | "PhD qualifying exams" and "delete the paper's contribution, beat the authors" — research agents get much harder; Opus 5.5 leads 28/48 |
| 12-03 | [agnost: Benchmarks vs Production Evals](https://agnost.ai/blog/ai-agent-benchmarks-vs-production-evals/) | The year's definitive recap: the full SWE-bench decay story + production-eval playbook |
| 12-07 | [AutomationBench 1.5](https://zapier.com/blog/behind-the-scenes-automationbench-1-5/) (Zapier) | **pass^5 becomes the headline metric**, plus efficiency-adjusted "mastery"; Gemini 4 Neon xhigh leads at 71% (runner-up ≤45%) |
| 12-08 | [CoworkerBench](https://www.mercor.com/blog/coworkerbench/) (Mercor), [Langfuse trace-eval guide](https://langfuse.com/blog/2026-12-08-how-to-evaluate-agent-traces) | 100 workplace tasks that are "organizationally, not technically, hard"; the code + judge dual-track for traces becomes standard practice |
| 12-10 | [AA-CalendarBench](https://artificialanalysis.ai/articles/aa-calendarbench) (Artificial Analysis) + [Amazon Science audit](https://www.amazon.science/blog/shoring-up-the-automationbench-benchmark) | Calendar consistency pass^5 (four-way tie at 84.6%); Amazon's audit finds **40% of AutomationBench tasks defective**, and scaffold choice swings scores 40.7% vs 30.0% vs 13.2% |
| 12-11 | [PSIVal](https://research.meta.ai/blog/psival) (Meta) | Long-horizon personal-assistant north star: 37 "months of life" scenarios; best model 27.6% avg pass, pass^5 just 5.4%, up to 38 context compactions |
| 12-15 | [Cooperation Bench](https://labs.scale.com/blog/cooperation-bench) (Scale) | Multi-party workplace coordination: 21 staff + 41 outside contacts + 11 live tools, and the correct answer changes mid-task; GPT-6.2 Astra pass^3 only 39% |

## Four trends of the year (our judgment)

1. **pass^k went from τ-bench's lonely invention to the industry standard.** AutomationBench (pass^5), AA-CalendarBench (pass^5), PSIVal (pass^5), Cooperation Bench (pass^3) all made "every single time" the headline metric — Artificial Analysis put it best: *consistency separates models more than average score*.
2. **Defect audits became routine.** SWE-bench (59.4% problematic tasks) → SWE-bench Pro (30%) → AutomationBench (40%): no large benchmark is trustworthy unaudited. And **the harness is a first-class experimental variable** (same model, 3× score difference across scaffolds).
3. **Static items are giving way to dynamic multi-party environments.** GAIA-2 (asynchronous) → Cooperation Bench (the correct answer changes mid-task, stakeholders conflict) — "the world keeps running while the agent works" is now the default design.
4. **Scoring expanded from "correct" to "correct + efficient + compliant."** AutomationBench's mastery (efficiency-adjusted), PSIVal's utility bar (safety/privacy/authority), Cooperation Bench's never-do penalties — the era of the bare success rate is over.

---

Previous: [09 Benchmark Results](09-benchmark-results.md) ｜ Back to [README](../../README.md)
