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

## 9.9 Chinese-model agent rankings (ReLE leaderboard, 2026-12)

> Source: [chinese-llm-benchmark (ReLE)](https://github.com/jeinlee1991/chinese-llm-benchmark) — the most frequently updated Chinese-LLM evaluation leaderboard (428 models, 7 domains, ~300 dimensions, weekly updates). Its "agent & tool use" domain averages TAU (τ-bench) and BFCL-V3; full tables live in its [leaderboard directory](https://github.com/jeinlee1991/chinese-llm-benchmark/tree/main/leaderboard).

### TAU (τ-bench, airline + retail)

| # | Model | Organization (type) | Accuracy |
| ---: | --- | --- | --- |
| 1 | deepseek-v4-pro | DeepSeek (open) | 77.5% |
| 2 | gpt-6.2-astra | OpenAI (commercial) | 77.5% |
| 3 | hy4-preview | Tencent (open) | 77.5% |
| 4 | glm-5.4 | Zhipu AI (commercial) | 77.5% |
| 5 | kimi-k3.1-pro | Moonshot AI (open) | 77.5% |
| 6 | claude-opus-4.8 | Anthropic (commercial) | 77.5% |
| 7 | gemini-4-argon | Google (commercial) | 75.0% |
| 8 | mimo-v2.5-pro | Xiaomi (open) | 75.0% |

→ The top tier is jointly held by open Chinese models and frontier commercial ones: DeepSeek, Tencent Hunyuan, GLM, Kimi and Xiaomi are now tied with GPT/Claude.

### BFCL-V3 (Berkeley function calling)

| # | Model | Organization (type) | Accuracy |
| ---: | --- | --- | --- |
| 1 | gemini-4-carbon | Google (commercial) | 79.1% |
| 2 | gemini-4-neon | Google (commercial) | 77.3% |
| 3 | MiniMax-M2.7 | MiniMax (commercial) | 76.5% |
| 4 | GLM-5.1 | Zhipu AI (open) | 76.0% |
| 5 | glm-5.2 | Zhipu AI (open) | 75.7% |
| 6 | claude-opus-5.5 | Anthropic (commercial) | 74.1% |

→ Gemini-4 leads tool calling, with MiniMax / GLM within 3 points.

**Two caveats**: ① ReLE's own changelog notes the gpt-6.2 series scores abnormally low on BFCL-V3 and may underestimate its true ability — one more case for "read single-benchmark scores with care" (see [doc 06](06-challenges-and-best-practices.md)); ② the same project also runs a [coding board](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/leaderboard/Terminal-Bench-2.0.md) (livecodebench + Terminal-Bench-2.0) and an [LMArena+AA composite](https://github.com/jeinlee1991/chinese-llm-benchmark/blob/main/LMArena+AA.md).

## 9.10 Three-year trends at a glance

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
