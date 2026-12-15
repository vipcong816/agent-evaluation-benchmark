![Agent Evaluation & Benchmarks — 60+ benchmarks, bilingual, evalkit code, updated 2026-12](assets/banner.svg)

# Agent 评测方法与基准数据集（Agent Evaluation & Benchmarks）

**[English](README.md)** | **中文**

[![Stars](https://img.shields.io/github/stars/vipcong816/agent-evaluation-benchmark?style=social)](https://github.com/vipcong816/agent-evaluation-benchmark/stargazers)
[![Forks](https://img.shields.io/github/forks/vipcong816/agent-evaluation-benchmark?style=social)](https://github.com/vipcong816/agent-evaluation-benchmark/forks)
[![Last Commit](https://img.shields.io/github/last-commit/vipcong816/agent-evaluation-benchmark)](https://github.com/vipcong816/agent-evaluation-benchmark/commits/master)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![evalkit tests](https://github.com/vipcong816/agent-evaluation-benchmark/actions/workflows/evalkit-tests.yml/badge.svg)](https://github.com/vipcong816/agent-evaluation-benchmark/actions/workflows/evalkit-tests.yml)

> 系统梳理 AI Agent（LLM Agent）的**评测方法** + 收录国内外 **60+ 个 Agent 基准数据集**全景：评什么、怎么评、用什么评、有哪些坑。
> **唯一同时覆盖国内与国外 Agent 基准的中英双语总结——附带可运行代码（[`evalkit/`](evalkit/)）与[前人评测结果](docs/09-基准评测结果汇总.md)。**
> 内容持续更新，当前核验至 **2026-12**。觉得有用欢迎 ⭐ Star。
>
> 📌 全部文档中英双语：中文版在 [`docs/`](docs/)，英文版在 [`docs/en/`](docs/en/)。

## 🔥 更新记录

- **[2026-12-14]** 仓库更名 `agent-evaluation-benchmark`；README 全面改版（徽章、双语、知识地图）。
- **[2026-12-15]** 整合 [chinese-llm-benchmark（ReLE）](https://github.com/jeinlee1991/chinese-llm-benchmark) 数据：[09 篇](docs/09-基准评测结果汇总.md)新增中文大模型 Agent 榜（TAU / BFCL-V3 前列成绩）、[05 篇](docs/05-评测工具与框架.md)新增 12 个评测工具的社区热度星数、[07 篇](docs/07-参考资料.md)新增中文榜单资源区。
- **[2026-12-14]** 实战向内容升级：[11-LLM评委提示词模板库](docs/11-LLM评委提示词模板库.md)（复制即用）、[12-评测速查手册](docs/12-评测速查手册.md)（一页收藏）、机器可读数据 [`data/benchmarks.json`](data/benchmarks.json)（83 条）、[09 篇](docs/09-基准评测结果汇总.md)新增趋势图。
- **[2026-12-14]** 新增 [10-英文基准数据集详解](docs/10-英文基准数据集详解.md)：~20 个最重要英文（国际）基准的逐个档案（任务形式、环境、评分、榜单状态、适用场景）。
- **[2026-12-14]** 新增 [09-基准评测结果汇总](docs/09-基准评测结果汇总.md)：各基准官方发布过的代表性成绩（GAIA 15%→94.35%、τ-bench pass^8 <25%、OSWorld 人机差距、安全服从率），全部标注时间与来源。
- **[2026-12-14]** 新增 [`evalkit/`](evalkit/) 通用评测工具包：确定性评分器、分维度 LLM 评委、pass@k/pass^k 统计、运行框架与 Markdown 报告，零依赖，含 39 个单元测试。
- **[2026-12-14]** 全部文档实现中英双语——01–08 英文版见 [`docs/en/`](docs/en/)。
- **[2026-12-14]** 新增 [08-国内外Agent基准数据集](docs/08-国内外Agent基准数据集.md)：60+ 基准全景目录（国内 25+，国外 40+），含机构、规模、评分方式与选用速查。
- **[2026-12-14]** 首次发布：01–07 评测方法体系（概述 / 维度指标 / 基准深析 / 方法学 / 工具 / 最佳实践 / 参考资料）。

## 📖 目录

| 文档 | 内容 |
| --- | --- |
| [01-评测概述](docs/01-评测概述.md) | 🧭 什么是 Agent 评测、与传统 LLM 评测的区别、难点与评测分层 |
| [02-评测维度与指标](docs/02-评测维度与指标.md) | 📏 能力维度、结果 / 过程 / 可靠性 / 成本 / 安全五类指标，pass@k 与 pass^k |
| [03-主流评测基准](docs/03-主流评测基准.md) | 🔍 SWE-bench 系列、τ-bench 系列、GAIA / GAIA-2、WebArena、OSWorld、Terminal-Bench 现状深析 |
| [08-国内外Agent基准数据集](docs/08-国内外Agent基准数据集.md) | 🗂️ **60+ 基准数据集全景目录**（国内 / 国外分区，按能力域分类 + 选用速查） |
| [09-基准评测结果汇总](docs/09-基准评测结果汇总.md) | 🏆 前人**公开发布的评测结果**（标注时间与来源）、人机差距、三年趋势曲线 |
| [10-英文基准数据集详解](docs/10-英文基准数据集详解.md) | 🔬 ~20 个最重要**英文（国际）基准**的逐个档案：任务形式、环境、评分、状态、适用场景 |
| [11-LLM评委提示词模板库](docs/11-LLM评委提示词模板库.md) | 🧾 复制即用的 **LLM 评委提示词模板**（9 个维度：grounding、虚假完成、安全……）+ 使用军规 |
| [12-评测速查手册](docs/12-评测速查手册.md) | ⚡ 一页收藏版**速查手册**：指标、评分器决策树、基准速选、上线清单 |

**数据**：机器可读基准清单——[`data/benchmarks.json`](data/benchmarks.json) ｜ [`data/benchmarks.csv`](data/benchmarks.csv)(83 条，字段说明见 [`data/README.md`](data/README.md))。
| [04-评测方法学](docs/04-评测方法学.md) | 🧪 结果评测 vs 轨迹评测、确定性评分器、LLM-as-Judge、人工评测、离线 vs 在线 |
| [05-评测工具与框架](docs/05-评测工具与框架.md) | 🛠️ LangSmith、Langfuse、Inspect AI、DeepEval、Promptfoo 等选型对比 |
| [06-挑战与最佳实践](docs/06-挑战与最佳实践.md) | ⚠️ 污染 / 非确定性 / 成本三难、基准磨损、评委偏差、落地 Checklist |
| [07-参考资料](docs/07-参考资料.md) | 📚 论文、综述、官方文档与工程博客链接 |

## 🧰 Evalkit —— 可运行的评测代码

[`evalkit/`](evalkit/) 是把方法论落成代码的零依赖 Python 工具包：

- 确定性评分器（终态匹配、循环/盲目重试检测、步数预算、工具名单）；
- 规矩的 LLM 评委：分维度 rubric、`"unknown"` 逃生、多数投票、版本锁定；
- 可靠性统计：`pass@k` / `pass^k` / Wilson 置信区间 / 成本记账；
- 运行框架（每任务 N 次试验、并发、JSONL 落盘）+ 带失败归因的 Markdown 报告。

```bash
cd evalkit && pip install pyyaml   # 仅 YAML 任务文件需要
$env:PYTHONPATH="src"; python -m agent_eval run --tasks examples/tasks.yaml --agent examples.toy_agent:refund_agent
```

开箱即可离线运行（内置玩具 Agent，无需 API key），含 39 个单元测试。文档：[evalkit/README_CN.md](evalkit/README_CN.md) ｜ [English](evalkit/README.md)。

## 🗺️ 知识地图

```mermaid
mindmap
  root((Agent 评测))
    评什么
      结果质量
      过程轨迹
      可靠性 pass@k / pass^k
      成本 token / 时延 / 步骤
      安全合规
    怎么评
      确定性代码评分器
      LLM-as-Judge
      人工校准
      离线回归 + 在线监控
    用什么评
      60+ 基准数据集
        国内 25+
        国外 40+
      评测工具与框架
    有哪些坑
      数据污染
      非确定性
      成本三难
      基准磨损
```

## ⚡ 一页速览

**评测对象三层**：模型层（基座能力）→ 框架层（规划/工具编排）→ 系统层（端到端产品表现）。

**评测内容五维**：结果质量、过程轨迹、可靠性（多次运行一致性）、成本（token/时延/步骤）、安全合规。

**评分器优先级**：确定性代码检查 > LLM 评委（配 rubric）> 人工抽检。能用代码判的绝不用模型判。

**可靠性关键区分**：

- `pass@k` —— k 次里至少成 1 次（"能不能做到"）
- `pass^k` —— k 次全部成功（"能不能每次都做到"，τ-bench 提出，生产环境更看重）

**基准使用原则**（2026-12 现状）：

- 编码：SWE-bench Verified 已于 2026-02 被 OpenAI 停止报告（污染），SWE-bench Pro 亦被发现约 30% 任务有问题 —— 分数需谨慎解读；
- 客服/工具策略遵循：τ-bench / τ² / τ³ 系列仍是可靠性评测标杆；
- 通用助理：GAIA 已饱和（榜首 94.35%），转向 GAIA-2（最佳 pass@1 约 42%）；
- 中文场景：BrowseComp-ZH、xbench-DeepSearch、MMBench-GUI 等国内基准快速崛起，详见 [08 篇](docs/08-国内外Agent基准数据集.md)；
- 没有任何公开基准同时控制住了污染、非确定性、成本三大威胁 —— **生产环境必须自建评测集**。

## 🚀 快速上手建议

1. 先定义任务的**可自动验证的成功标准**（终态检查），再考虑轨迹评分；
2. 每个任务配**参考解**，跑不通参考解的任务 = 坏任务；
3. 多轮重复运行（至少 4 次），报告 pass^k 和置信区间，而不是单次分数；
4. LLM 评委必须按维度拆分 rubric、留 "unknown" 选项，并用人工标注子集校准；
5. 记录每次运行的**成本**（token、时长、步骤数）作为一等指标。

## 🤝 如何贡献

欢迎补充新基准、更新基准状态、修正错误！请先阅读 [贡献指南](CONTRIBUTING.md)——小改动直接提 PR，新增基准建议先开 Issue 讨论。

## 📌 引用

如果本仓库对你的研究或工作有帮助，可以引用：

```bibtex
@misc{agent-evaluation-benchmark,
  title  = {Agent Evaluation \& Benchmarks: Agent 评测方法与基准数据集总结},
  author = {vipcong816},
  year   = {2026},
  url    = {https://github.com/vipcong816/agent-evaluation-benchmark}
}
```

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=vipcong816/agent-evaluation-benchmark&type=Date)](https://star-history.com/#vipcong816/agent-evaluation-benchmark&Date)

## 📄 License

本仓库内容采用 [CC BY 4.0](LICENSE) 协议：可自由分享与改编，需署名并保留链接。

---

*维护说明：本仓库为知识整理，基准现状有时效性，引用分数请以官方榜单为准。*
