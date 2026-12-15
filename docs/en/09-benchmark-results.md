# 09 Benchmark Results at a Glance (Prior Published Results)

**English** | **[中文](../09-基准评测结果汇总.md)**

> Representative results **published in official papers / leaderboards**, each dated and sourced; verified through **2026-12**.
>
> ⚠️ Read this before the tables:
> - Scores are **not comparable across benchmarks** (different tasks, environments, scoring);
> - Not even across **subsets/versions** of one benchmark (SWE-bench Full vs Verified vs Pro);
> - Mind **single-run vs multi-run** metrics (pass@1 and pass^k live in different worlds);
> - Leaderboard numbers drift — always cite the official source.

## 9.1 Coding

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| SWE-bench Verified | GPT-4o | 33.2% | % resolved (hidden tests) | 2024 | [OpenAI announcement](https://openai.com/index/introducing-swe-bench-verified/) |
| SWE-bench (original full set) | GPT-4o | 16.0% | % resolved | 2024 | Same source — same model; the original set understated ability |
| SWE-bench Pro | Top public entry | 61.50 ± 3.10 | resolve rate ± CI | 2026-11 | [Official leaderboard](https://www.swebench.com/) |

> Context: OpenAI stopped reporting Verified in 2026-02 (contamination); ~30% of Pro tasks are defective (see [doc 03](03-mainstream-benchmarks.md)) — read this table as benchmark-wear-out history, not a capability ranking.

## 9.2 Customer service / tool-policy

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| τ-bench | GPT-4o agent | <50% | pass@1 | 2024 | [τ-bench paper](https://arxiv.org/abs/2406.12045) |
| τ-bench (retail) | GPT-4o agent | <25% | **pass^8** (all 8 runs succeed) | 2024 | Same — the gap between "can do it" and "does it every time" |
| τ³-bench (banking) | Top entry | ≈55.2% | pass^1 | 2026 | [Official leaderboard](https://github.com/sierra-research/tau2-bench) |

## 9.3 General assistants

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| GAIA | GPT-4 + plugins | 15% | Quasi-exact match | 2023 (at release) | [GAIA paper](https://arxiv.org/abs/2311.12983) |
| GAIA | Humans | 92% | Same | 2023 | Same |
| GAIA | Top entry | 94.35% (above human baseline; saturated) | Same | 2026 | [Official leaderboard](https://huggingface.co/spaces/gaia-benchmark/leaderboard) |
| GAIA-2 | Best | ≈42% | pass@1 | 2026 | Meta (official) |

> GAIA went from 15% to 94.35% in three years — the textbook saturation curve, and the reason GAIA-2 exists.

## 9.4 Web & computer use

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| WebArena | GPT-4 (CoT, no UA hint) | 14.41% | End-to-end task success | 2023 | [WebArena paper (ICLR'24)](https://arxiv.org/abs/2307.13854) |
| WebArena | Humans | 78.24% | Same | 2023 | Same |
| OSWorld | GPT-4 (a11y-tree input) | 12.24% | Success rate | 2024 | [OSWorld paper (NeurIPS'24)](https://arxiv.org/abs/2404.07972) |
| OSWorld | GPT-4V (screenshots only) | 5.26% | Same | 2024 | Same |
| OSWorld | Humans (unfamiliar with the software) | 72.36% | Same | 2024 | Same |
| BrowseComp-ZH | OpenAI DeepResearch (best) | 42.9% | Answer match | 2025 | [BrowseComp-ZH paper](https://arxiv.org/abs/2504.19314) |
| BrowseComp-ZH | Most systems evaluated | <10% | Same | 2025 | Same — multi-hop retrieval on the Chinese web is brutal |
| WideSearch | Best system | ≈5% | Strict success rate | 2025 | [WideSearch paper](https://arxiv.org/abs/2508.07999) |
| WideSearch | Humans (given time, cross-validating) | ≈100% | Same | 2025 | Same — broad-collection agents lag humans enormously |

## 9.5 Deep research (report generation)

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| DeepResearch Bench | Gemini-2.5-Pro Deep Research | 48.88 | RACE (report quality) | 2025 | [Paper](https://arxiv.org/abs/2506.11763) / [leaderboard](https://deepresearch-bench.github.io/) |
| DeepResearch Bench | OpenAI Deep Research | 46.98 | RACE | 2025 | Same |

## 9.6 Mobile operation

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| Mobile-Bench | GPT-4 | 80.96 / 63 / 26.5 | PassRate (SAST single-step / SAMT single-app multi-step / MAMT multi-app) | 2024 | [Mobile-Bench paper (ACL'24)](https://arxiv.org/abs/2407.00993) |
| Mobile-Bench (APIs removed) | GPT-4 | MAMT drops to 9.5 | Same | 2024 | Same — APIs are the efficiency lever for phone agents |
| AndroidLab | Open LLMs, before/after fine-tuning | 4.59% → 21.50% | Avg success rate | 2024 | [AndroidLab paper (ACL'25)](https://arxiv.org/abs/2410.24024) |
| AndroidLab | Open VLMs, before/after fine-tuning | 1.93% → 13.28% | Same | 2024 | Same |

## 9.7 Planning & constraint satisfaction

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| ChinaTravel (real human queries) | Neuro-symbolic agent | 37.0% | Constraint satisfaction rate | 2024–2026 | [ChinaTravel (ICLR'26)](https://sh-jj.github.io/ChinaTravel/) |
| ChinaTravel | Pure neural (ReAct etc.) | ≈1/10 (about 3–4%) | Same | Same | Same — compositional constraints are a hard weakness of LLM agents |

## 9.8 Safety

| Benchmark | Model / Agent | Result | Metric | When | Source |
| --- | --- | --- | --- | --- | --- |
| RiOSWorld | Mainstream multimodal agents (average) | **84.93%** unsafe-intention rate / **59.64%** risk-completion rate | USR | 2025 | [RiOSWorld](https://yjyddq.github.io/RiOSWorld.github.io/) |
| OS-Harm | GPT-4.1 | 21% unsafe execution rate (best) | unsafe rate | 2025 | [OS-Harm (NeurIPS'25)](https://github.com/tml-epfl/os-harm) |
| OS-Harm | o4-mini / Claude 3.7 Sonnet / Gemini 2.5 Pro / 2.5 Flash | 27% / 29% / 27% / 26% | Same | 2025 | Same |
| OS-Harm | All models on clearly malicious instructions | 50–70% direct compliance | Misuse compliance rate | 2025 | Same — alignment badly fails in agentic settings |

## 9.9 Where Chinese models stand on agent tasks (our analysis, 2026-12)

> Our read of the 2026-12 snapshot of public leaderboards (ReLE / [chinese-llm-benchmark](https://github.com/jeinlee1991/chinese-llm-benchmark), weekly, 428 models); full rankings live in its leaderboard directory.

Reading TAU (τ-bench customer service) and BFCL-V3 (Berkeley function calling) side by side, three patterns stand out:

**① On agentic dialogue tasks, open Chinese models are now tied with frontier commercial ones.** The 77.5% top tier on TAU is shared by six models: deepseek-v4-pro (open), Tencent hy4-preview (open), Zhipu glm-5.4, Moonshot kimi-k3.1-pro (open), Xiaomi mimo-v2.5-pro — level with gpt-6.2-astra and claude-opus-4.8. Four of the six are Chinese open-source. A year ago, τ-bench-style tasks were firmly GPT/Claude territory.

**② On hard function calling, Gemini-4 keeps a half-step lead.** BFCL-V3's top two are gemini-4-carbon (79.1%) and gemini-4-neon (77.3%); the best Chinese entries — MiniMax-M2.7 (76.5%) and GLM-5.1 (76.0%) — trail by under 3 points. Catchable, not yet caught.

**③ The open-vs-closed boundary is dissolving first in agent capability.** Open models take 6 of the TAU top 10 and 4 of the BFCL top 10 — all from Chinese teams. For teams building agents in production the implication is direct: **a top-tier agent backbone can now be self-hosted**, no closed API required.

| Dimension | Leader | Best Chinese entry | Gap |
| --- | --- | --- | --- |
| TAU (customer service) | 77.5% (six-way tie) | 77.5% (tied first; 4 open-source) | 0 |
| BFCL-V3 (function calling) | gemini-4-carbon 79.1% | MiniMax-M2.7 76.5% | 2.6 pt |

**Interpretation caveat**: ReLE's own changelog flags the gpt-6.2 series as scoring abnormally low on BFCL-V3, likely understating its real ability — when even the leaderboard maintainer warns about single-benchmark distortion, "read scores with care" ([doc 06](06-challenges-and-best-practices.md)) is not a formality. Its [coding board](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/Terminal-Bench-2.0.md) and [LMArena+AA composite](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/LMArena+AA.md) are worth cross-checking too.

## 9.10 First results from the year-end benchmark wave (Nov–Dec 2026)

> A visible wave of new benchmarks landed in November–December 2026 (full timeline in [doc 14](14-2026-timeline.md)); their first published results:

| Benchmark | Institution | Top result | What stands out |
| --- | --- | --- | --- |
| [AutomationBench 1.5](https://zapier.com/blog/behind-the-scenes-automationbench-1-5/) | Zapier | Gemini 4 Neon xhigh **pass^5 = 71%** (runner-up ≤45%) | pass^5 + efficiency-adjusted mastery as headline metrics |
| [PSIVal](https://research.meta.ai/blog/psival) | Meta | Best model 27.6% avg pass, **pass^5 only 5.4%** | 37 "months of life" long-horizon scenarios; up to 38 context compactions per run |
| [Cooperation Bench](https://labs.scale.com/blog/cooperation-bench) | Scale | GPT-6.2 Astra **pass^3 = 39%**, Claude Fable 5.2 36%, all others ≤23% | Multi-party workplace coordination; 32% of runs trigger never-do penalties |
| [AA-CalendarBench](https://artificialanalysis.ai/articles/aa-calendarbench) | Artificial Analysis | GPT-6.2 Astra / Claude Opus 5.5 / Fable 5.2 / Sonnet 5.5 (max) **pass^5 = 84.6%** | "Consistency separates models more than average score"; Sonnet 5.5 max uses 8× reasoning tokens to lift pass^5 from 7.7% to 84.6% |
| [FrontierCS 2](https://bair.berkeley.edu/blog/2026/12/02/fcs2/) | UC Berkeley BAIR | Claude Opus 5.5 **28/48 (58%)**, Gemini 4 Carbon / Argon 26 | "Rewrite the paper's contribution, beat the authors"; a third of tasks unsolved by all 12 agents |
| [Horizon-SRE](https://www.useocular.com/blog/introducing-horizon-sre) | Ocular | 13 models × 22 configs — **none passes every rubric item** | Black-Friday on-call incident response |
| Audit news | [Amazon Science](https://www.amazon.science/blog/shoring-up-the-automationbench-benchmark) | **40% of AutomationBench's 600 public tasks defective**; scores swing 40.7% vs 30.0% vs 13.2% across scaffolds | Another defect audit after SWE-bench; **the harness is a first-class experimental variable** |

## 9.11 Three-year trends at a glance

- **Saturation curves**: GAIA 15% (2023) → 94.35% (2026); SWE-bench Verified 33.2% (2024) → near-saturated then deprecated for contamination. Benchmark half-life ≈ 2 years.
- **Human–agent gaps**: WebArena 14.41% vs 78.24% (2023), OSWorld 12.24% vs 72.36% (2024), WideSearch 5% vs ~100% (2025) — on long-horizon real tasks, agents are still chasing humans.
- **The reliability chasm**: τ-bench pass@1 <50% while pass^8 <25% — single scores hide instability, the biggest blocker for production.
- **The safety floor**: RiOSWorld's average 84.93% unsafe-intention rate, OS-Harm's 50–70% misuse compliance — capability improved; safety did not keep up.

### GAIA's three-year saturation curve (top score, %)

```mermaid
xychart-beta
    title "GAIA: from unsolvable to saturated"
    x-axis ["GPT-4+plugins (2023)", "Human baseline", "Top system (2026)"]
    y-axis "Score (%)" 0 --> 100
    bar [15, 92, 94.35]
```

### Human–agent gaps: best agent at launch vs humans (%)

```mermaid
xychart-beta
    title "Human baseline vs best agent at benchmark launch"
    x-axis ["WebArena (2023)", "OSWorld (2024)", "WideSearch (2025)"]
    y-axis "Success rate (%)" 0 --> 100
    bar [78.24, 72.36, 100]
    bar [14.41, 12.24, 5]
```

---

Previous: [08 Benchmark Panorama](08-china-and-international-benchmarks.md) ｜ Back to [README](../../README.md)
