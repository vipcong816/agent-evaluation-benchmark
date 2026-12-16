![Agent Evaluation Benchmark — 90+ benchmarks, bilingual, evalkit code, updated 2026-12](assets/banner.svg)

# Agent Evaluation Benchmark

**English** | **[中文](README_CN.md)**

[![Stars](https://img.shields.io/github/stars/vipcong816/agent-evaluation-benchmark?style=social)](https://github.com/vipcong816/agent-evaluation-benchmark/stargazers)
[![Forks](https://img.shields.io/github/forks/vipcong816/agent-evaluation-benchmark?style=social)](https://github.com/vipcong816/agent-evaluation-benchmark/forks)
[![Last Commit](https://img.shields.io/github/last-commit/vipcong816/agent-evaluation-benchmark)](https://github.com/vipcong816/agent-evaluation-benchmark/commits/master)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![evalkit tests](https://github.com/vipcong816/agent-evaluation-benchmark/actions/workflows/evalkit-tests.yml/badge.svg)](https://github.com/vipcong816/agent-evaluation-benchmark/actions/workflows/evalkit-tests.yml)

> A curated, continuously-updated summary of **AI agent (LLM agent) evaluation methods**, plus a panorama of **90+ agent benchmarks** from Chinese and international teams: what to measure, how to measure, what to measure with, and what can go wrong.
> **Benchmarks in this index:** SWE-bench, Terminal-Bench, τ-bench (tau-bench), GAIA, WebArena, OSWorld, AgentBench, BFCL, BrowseComp-ZH, xbench — methods, published scores, judge prompts, and a Python harness. 中文同页可检索：AI Agent 评测、Agent 评测基准、Agent 基准数据集、LLM Agent 评测。
> **Freshness policy**: methodology & commentary sources are all from **2026+**; benchmark original papers are tagged by release year (historical record), with status re-verified against 2026 sources.
> **The only bilingual (EN/中文) tracker covering both Chinese and international agent benchmarks — with runnable code ([`evalkit/`](evalkit/)) and [published results](docs/en/09-benchmark-results.md).**
> Verified up to **Dec 2026**. If this helps you, a ⭐ is appreciated.
>
> 📌 All documents are bilingual: English versions under [`docs/en/`](docs/en/), Chinese versions under [`docs/`](docs/) (Chinese entry point: [README_CN.md](README_CN.md)).

## 🔥 News

- **[2026-12-16]** Search-snippet pass: GitHub About text and the opening lines of both READMEs now lead with the queries people type (`agent evaluation benchmark`, `AI Agent 评测`) and the benchmark names searched alongside them (SWE-bench, GAIA, WebArena, τ-bench, OSWorld, AgentBench).
- **[2026-12-14]** Repo renamed to `agent-evaluation-benchmark`; README redesigned (badges, bilingual, knowledge map).
- **[2026-12-15]** AI-discoverability pass: added [`CITATION.cff`](CITATION.cff) (GitHub citation widget) and [`llms.txt`](llms.txt) (LLM-readable project summary); description and topics tuned to search phrases like "agent evaluation benchmark".
- **[2026-12-15]** 2026-freshness pass: added [14 - 2026 Timeline](docs/en/14-2026-timeline.md); the **December benchmark wave** (AutomationBench 1.5, PSIVal, Cooperation Bench, AA-CalendarBench, FrontierCS 2, QualsBench, CoworkerBench, Horizon-SRE) into [doc 08](docs/en/08-china-and-international-benchmarks.md) + [doc 09](docs/en/09-benchmark-results.md) + `data/` (91 entries); [freshness policy](docs/en/07-references.md) formalized — all methodology sources from 2026+.
- **[2026-12-15]** Added [13 - Benchmarks by Industry](docs/en/13-industry-vertical-benchmarks.md) (coverage grades + whitespace build advice); README TOC rebuilt as a grouped, section-detailed map.
- **[2026-12-15]** New analysis: [where Chinese models stand on agent tasks](docs/en/09-benchmark-results.md) in doc 09; [eval-tool popularity tiers](docs/en/05-tools-and-frameworks.md) in doc 05; [benchmark landscape analysis](docs/en/08-china-and-international-benchmarks.md) computed from `data/benchmarks.json` (yearly explosion, domain hotspots, half-life) in doc 08 §8.5; Chinese-leaderboard resources in [doc 07](docs/en/07-references.md).
- **[2026-12-14]** Practitioner content upgrade: [11 - Judge Prompt Library](docs/en/11-judge-prompt-library.md) (copy-paste templates), [12 - Cheatsheet](docs/en/12-cheatsheet.md) (one-page reference), machine-readable [`data/benchmarks.json`](data/benchmarks.json) (83 entries), trend charts in [doc 09](docs/en/09-benchmark-results.md).
- **[2026-12-14]** Added [10 - International Benchmarks in Detail](docs/en/10-international-benchmarks.md): per-dataset profiles of the ~20 most important English benchmarks (task format, environment, scoring, leaderboard status, when to use).
- **[2026-12-14]** Added [09 - Benchmark Results at a Glance](docs/en/09-benchmark-results.md): published results across major benchmarks (GAIA 15%→94.35%, τ-bench pass^8 <25%, OSWorld vs humans, safety compliance rates), each dated and sourced.
- **[2026-12-14]** Added [`evalkit/`](evalkit/): a zero-dependency Python toolkit implementing the methodology — deterministic graders, per-dimension LLM judge, pass@k/pass^k stats, harness + markdown reports, with 39 unit tests.
- **[2026-12-14]** All documents are now bilingual — English versions of docs 01–08 live under [`docs/en/`](docs/en/).
- **[2026-12-14]** Added [08 - Chinese & International Agent Benchmarks](docs/en/08-china-and-international-benchmarks.md): a panorama of 60+ benchmarks (25+ from Chinese teams, 40+ international) with institution, size, scoring method, and a quick-pick table.
- **[2026-12-14]** Initial release: docs 01–07, the evaluation methodology series (overview / metrics / benchmark deep-dives / methodology / tools / best practices / references).

## 📖 Contents

**🧭 Methodology — how to evaluate agents**

- **[01 Overview](docs/en/01-overview.md)** — the dependent-step test · 4 hard problems (non-determinism, attribution, equivalent paths, cost) · 3 evaluation layers · anatomy of a complete eval · where evals sit in the dev loop
- **[02 Dimensions & Metrics](docs/en/02-dimensions-and-metrics.md)** — capability dimensions · outcome / trajectory / reliability / cost / safety metrics · pass@k vs pass^k · per-scenario metric cheat table
- **[04 Methodology](docs/en/04-methodology.md)** — outcome vs trajectory evals · the three grader types · LLM-judge biases & mitigations · statistical rigor · offline vs online · task design · production evals
- **[05 Tools & Frameworks](docs/en/05-tools-and-frameworks.md)** — tool comparison · popularity tiers (2026-12 stars) · trajectory-eval patterns · selection advice · minimal self-built pipeline
- **[06 Challenges & Best Practices](docs/en/06-challenges-and-best-practices.md)** — contamination / non-determinism / cost trilemma · benchmark wear-out · judge failure modes · environment noise · the production gap · checklists · trends
- **[07 References](docs/en/07-references.md)** — surveys · engineering guides · benchmark links · Chinese leaderboards & data resources

**🗂️ Benchmarks & results — what to measure with, and what others achieved**

- **[03 Mainstream Benchmarks](docs/en/03-mainstream-benchmarks.md)** — status quick-table · SWE-bench's rise & fall · τ-bench family & pass^k · GAIA saturation · web/OS benchmarks · safety · the 4-question checklist
- **[08 Benchmark Panorama](docs/en/08-china-and-international-benchmarks.md)** — 83 datasets · Chinese teams: general / tool use / deep search / GUI & mobile / coding & data / industry / safety · international: 10 domains · quick-pick table · §8.5 landscape analysis
- **[09 Benchmark Results](docs/en/09-benchmark-results.md)** — published scores by domain (coding, customer service, general, web/computer, deep research, mobile, planning, safety) · Chinese-model agent landscape (our analysis) · saturation & human-gap charts
- **[10 International Benchmarks in Detail](docs/en/10-international-benchmarks.md)** — per-dataset profiles of ~20 major English benchmarks · selection summary
- **[13 Benchmarks by Industry](docs/en/13-industry-vertical-benchmarks.md)** — software/IT · customer service & retail · medical · finance · legal · education · travel · workplace · research · safety · assistants & devices · whitespace & build advice
- **[14 2026 Timeline](docs/en/14-2026-timeline.md)** — the year in agent evaluation, month by month · pass^k goes mainstream · defect audits become routine · dynamic multi-party environments · correct + efficient + compliant scoring

**🧰 Practitioner toolkit — copy, run, reuse**

- **[11 Judge Prompt Library](docs/en/11-judge-prompt-library.md)** — 9 copy-paste judge templates (goal completion, grounding, false completion, policy, pairwise, safety…) + 6 usage rules
- **[12 Cheatsheet](docs/en/12-cheatsheet.md)** — metrics table · grader decision tree · benchmark quick-pick · judge rules · pre-launch checklist · 30-min quick start
- **[`evalkit/`](evalkit/)** — zero-dependency Python toolkit: deterministic graders · per-dimension LLM judge · pass@k/pass^k/Wilson CI stats · harness + markdown reports (39 unit tests)
- **[`data/`](data/)** — machine-readable benchmark list: [`benchmarks.json`](data/benchmarks.json) ｜ [`benchmarks.csv`](data/benchmarks.csv) (91 entries, schema in [`data/README.md`](data/README.md))

## 🧰 Evalkit — runnable code

[`evalkit/`](evalkit/) is a zero-dependency Python toolkit that turns the methodology into code:

- deterministic graders (final-state, loop/blind-retry detection, budgets, tool lists);
- LLM-as-a-Judge: per-dimension rubrics, `"unknown"` escape, majority voting, version pinning;
- reliability stats: `pass@k` / `pass^k` / Wilson CI / cost accounting;
- harness (N trials, concurrency, JSONL logs) + markdown reports with failure taxonomy.

```bash
cd evalkit && pip install pyyaml   # only needed for YAML task files
PYTHONPATH=src python -m agent_eval run --tasks examples/tasks.yaml --agent examples.toy_agent:refund_agent
```

Runs offline out of the box (toy agent, no API key); 39 unit tests included. Docs: [evalkit/README.md](evalkit/README.md) ｜ [中文](evalkit/README_CN.md).

## 🗺️ Knowledge Map

```mermaid
mindmap
  root((Agent Evaluation))
    What to measure
      Outcome quality
      Trajectory quality
      Reliability pass@k / pass^k
      Cost tokens / latency / steps
      Safety
    How to measure
      Deterministic graders
      LLM-as-a-Judge
      Human calibration
      Offline regression + online monitoring
    What to measure with
      60+ benchmarks
        Chinese teams 25+
        International 40+
      Eval tools and frameworks
    Common pitfalls
      Data contamination
      Non-determinism
      Cost trilemma
      Benchmark wear-out
```

## ⚡ TL;DR

**Three evaluation layers**: model → framework (planning/tool orchestration) → system (end-to-end product).

**Five metric families**: outcome, trajectory, reliability (across repeated runs), cost (tokens/latency/steps), safety.

**Grader priority**: deterministic code checks > LLM judges (with rubrics) > human spot-checks. Never use a model to grade what code can grade.

**Reliability essentials**:

- `pass@k` — at least one success in k runs ("can it ever do it")
- `pass^k` — all k runs succeed ("does it do it every time", coined by τ-bench; what production cares about)

**Benchmark rules of thumb** (as of 2026-12):

- Coding: OpenAI stopped reporting SWE-bench Verified in Feb 2026 (contamination); ~30% of SWE-bench Pro tasks are broken — read scores with caution;
- Policy-bound tool use / customer service: the τ-bench / τ² / τ³ family remains the reliability gold standard;
- General assistants: GAIA is saturated (94.35% top score) → GAIA-2 (best pass@1 ≈ 42%);
- Chinese scenarios: domestic benchmarks are rising fast — BrowseComp-ZH, xbench-DeepSearch, MMBench-GUI, WideSearch, etc. (see doc 08);
- No public benchmark jointly controls contamination, non-determinism, and cost — **you must build your own eval set for production**.

## 🚀 Quick Start

1. Define an **automatically verifiable success criterion** (final-state check) before any trajectory scoring;
2. Give every task a **reference solution** — a task that fails its own reference solution is a broken task;
3. Run ≥4 independent trials per task; report pass^k and confidence intervals, never a single-run score;
4. Split LLM-judge rubrics into per-dimension calls, allow an "unknown" escape, and calibrate against a human-labeled subset;
5. Track **cost** (tokens, wall time, step count) as a first-class metric.

## 🤝 Contributing

Additions and corrections are welcome — new benchmarks, status updates, fixes. Please read the [contributing guide](CONTRIBUTING.md) first (Chinese): small fixes via PR directly; for new benchmarks, open an issue first.

## 📌 Citation

```bibtex
@misc{agent-evaluation-benchmark,
  title  = {Agent Evaluation \& Benchmarks: A Summary of Agent Evaluation Methods and Benchmark Datasets},
  author = {vipcong816},
  year   = {2026},
  url    = {https://github.com/vipcong816/agent-evaluation-benchmark}
}
```

Machine-readable citation (enables GitHub's "Cite this repository" button): [`CITATION.cff`](CITATION.cff). LLM-readable project summary: [`llms.txt`](llms.txt).

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=vipcong816/agent-evaluation-benchmark&type=Date)](https://star-history.com/#vipcong816/agent-evaluation-benchmark&Date)

## 📄 License

Content is licensed under [CC BY 4.0](LICENSE): free to share and adapt with attribution.

---

*Disclaimer: this is a knowledge curation. Benchmark status is time-sensitive — always check the official leaderboards for current numbers.*
