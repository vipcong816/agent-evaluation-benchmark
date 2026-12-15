# 13 分行业 Agent 基准地图

**[English](en/13-industry-vertical-benchmarks.md)** | **中文**

> 组织方式借鉴 [ReLE（chinese-llm-benchmark）](https://github.com/jeinlee1991/chinese-llm-benchmark) 的分行业榜单结构，但聚焦 **Agent 基准**：按行业垂直领域归类，标注覆盖度，并给出空白行业的自建建议（呼应 [8.5 节](08-国内外Agent基准数据集.md) 的格局分析）。
>
> 覆盖度图例：🟢 丰富（3+ 个基准）｜ 🟡 一般（1–2 个）｜ 🔴 空白（目录中暂无）

## 13.1 软件工程与 IT 运维 🟢

| 细分 | 基准 |
| --- | --- |
| Issue 修复 | [SWE-bench 家族](https://www.swebench.com/)（⚠️ 谨慎解读）、[Multi-SWE-bench](https://github.com/multi-swe-bench/multi-swe-bench)（字节，多语言）、[SWE-PolyBench](https://github.com/amazon-science/swe-polybench)（亚马逊） |
| 终端/运维 | [Terminal-Bench](https://www.tbench.ai/)、[InterCode](https://github.com/princeton-nlp/intercode)、[ITBench](https://github.com/IBM)（IBM，SRE）🟡 |
| ML 工程 | [MLE-bench](https://github.com/openai/mle-bench)、MLGym（Meta）、[MLAgentBench](https://github.com/snap-stanford/MLAgentBench) |
| 攻防 | Cybench（Stanford）、BountyBench |

**评**：最成熟的行业赛道；2026 的教训是「测试即评分」的脆弱性（SWE-bench 衰亡史，见 [03 篇](03-主流评测基准.md)）。

## 13.2 客服、零售与电商 🟢

| 基准 | 场景 |
| --- | --- |
| [τ-bench / τ² / τ³](https://github.com/sierra-research/tau2-bench)（Sierra） | 零售 / 航空 / 电信 / 银行客服，政策约束 + 模拟用户，pass^k |
| [WebShop](https://webshop-pnlp.github.io/)（Princeton） | 模拟电商购物决策（经典早期） |
| CRMArena（Salesforce） | CRM 客服/销售/分析任务 |

**评**：唯一以可靠性（pass^k）为核心指标的行业赛道。🔴 **中文客服政策遵循基准仍是空白**（τ-bench 全英文）——国内团队自建价值极高。

## 13.3 医疗与健康 🟡

- MedAgentBench（Stanford，2025）：300 个 EHR 操作任务，FHIR 标准接口状态校验。

**评**：全目录仅此 1 个。🔴 中文医疗 Agent 基准空白——合规（隐私）与专业评委是主要门槛，可参考其 FHIR 沙盒模式自建。

## 13.4 金融 🟡

- τ³-bench 银行域（Sierra，2026）：银行客服，榜首 pass^1 ≈ 55.2%；
- [DABstep](https://github.com/adyen/DABstep)（HF + Adyen）：450 个财务数据背景的多步数据分析任务。

**评**：尚无专门面向金融 Agent（投研、风控、合规审查）的基准 🔴。金融的核心是「政策遵循 + 危险操作拦截」，可仿 τ-bench 的政策约束设计自建。

## 13.5 法律与政务 🔴

- **空白**：目录中无专门基准。ReLE 的法律榜是司法考试静态题（LLM 评测），不是 Agent 基准。

**自建建议**：合同/文书检索 + 合规审查类任务，评分以「引用法条/条款的 grounding」为主，LLM 评委 + 律师标注集校准（方法见 [04](04-评测方法学.md)/[11 篇](11-LLM评委提示词模板库.md)）。

## 13.6 教育 🔴

- **空白**：ReLE 有教育榜（中高考题），但属静态 LLM 评测；辅导/批改/答疑 Agent 的基准暂无人做。

**自建建议**：多轮辅导轨迹难自动判分，建议任务拆解 + 部分分 + 评委评「教学有效性」（而非答案对错）。

## 13.7 旅行与本地生活 🟢

| 基准 | 风格 |
| --- | --- |
| [ChinaTravel](https://sh-jj.github.io/ChinaTravel/)（南大 LAMDA + 华为，ICLR'26） | **开放式**中文需求，组合约束 DSL 校验，沙盒 10 城 |
| [TravelPlanner](https://osu-nlp-group.github.io/TravelPlanner/)（OSU） | **槽位式**英文查询，1,225 条，约束满足率 |

**评**：一中一外、一开放一槽位，恰好构成方法学对照组（见两篇的共同结论：组合约束满足是 LLM Agent 硬伤）。

## 13.8 办公与通用职场 🟢

- [TheAgentCompany](https://the-agent-company.com/)（CMU）：模拟公司全岗位 175 任务，部分给分；
- [GDPval](https://openai.com/index/gdpval/)（OpenAI）：44 职业真实交付物，专家盲评；
- [WorkArena](https://github.com/ServiceNow/WorkArena)（ServiceNow）：企业 SaaS 600+ 任务；
- [xbench-Profession](https://xbench.org/profession/hr)（红杉）：招聘 / 营销真实业务流，挂钩经济价值。

## 13.9 科研与数据分析 🟢

- AI 研发：[PaperBench](https://openai.com/)（OpenAI，复现论文）、RE-Bench / HCAST（METR，人机耗时对比）、MLGym（Meta）；
- 科学发现：[ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench)（OSU）；
- 数据分析：[DABstep](https://github.com/adyen/DABstep)、[InfiAgent-DABench](https://github.com/InfiAgent/InfiAgent)（清华）、[Spider 2.0](https://spider2-sql.github.io/)（Yale，企业级 text2SQL）。

## 13.10 安全与红队 🟢

| 维度 | 基准 |
| --- | --- |
| 提示注入 | [AgentDojo](https://github.com/ethz-spylab/agentdojo)（ETH，事实标准）、InjecAgent |
| 桌面/操作安全 | [OS-Harm](https://github.com/tml-epfl/os-harm)（EPFL）、[RiOSWorld](https://github.com/yjyddq/RiOSWorld)（中文团队，492 任务） |
| 作恶倾向 | AgentHarm（MATS） |
| 后门/供应链 | BadAgent（清华）、ToolSword（浙大） |
| 攻防实战 | Cybench、BountyBench（Stanford） |

## 13.11 个人助理与终端设备 🟢

- 通用助理：[GAIA / GAIA-2](https://huggingface.co/spaces/gaia-benchmark/leaderboard)（Meta）、[AppWorld](https://github.com/StonyBrookNLP/appworld)（日常 App 生态）、[AssistantBench](https://assistantbench.github.io/)、Vending-Bench（长程经营）；
- 手机：[AndroidWorld](https://github.com/google-research/android_world)（Google）、[AndroidLab](https://github.com/THUDM/Android-Lab)（清华）、[Mobile-Bench](https://github.com/XiaoMi/MobileBench)（小米/北航）、AndroidControl、AITW。

## 13.12 营销与招聘 🟡

- [xbench-Profession](https://xbench.org/profession/hr)（红杉）：营销（50 个广告需求 × 836 候选 KOL）、招聘（50 个真实猎头任务），任务从企业日常业务流中持续收集。

## 13.13 空白行业与自建建议（我们的 TODO，借鉴 ReLE 的 TODO 机制）

| 行业 | 状态 | 为什么难做 | 自建建议 |
| --- | --- | --- | --- |
| 法律与政务 | 🔴 | 合规语义需专家评委 | 法条 grounding 为主，LLM 评委 + 律师标注集校准 |
| 教育 | 🔴 | 长程辅导轨迹难自动判分 | 任务拆解 + 部分分 + 「教学有效性」语义评分 |
| 医疗（中文） | 🔴 | 数据隐私与专业门槛 | 合成病历 + FHIR 沙盒（仿 MedAgentBench） |
| 金融 | 🔴 | 风险偏好与合规 | 政策约束 + 危险操作拦截测试（仿 τ-bench） |
| 中文客服 | 🔴 | τ-bench 为英文场景 | 中文政策文档 + LLM 模拟中文用户 + 终态数据库校验 |
| 制造业/供应链 | 🔴 | 环境难模拟 | 先做「检索+报告」类轻量任务，不上全流程 |

> 规律：空白行业的共同点不是「没人需要」，而是「环境难模拟 + 评分需专家」——按 [04 篇](04-评测方法学.md) 的方法论，从「可自动验证终态」的小任务切入，每个行业都能长出自己的 τ-bench。

---

上一篇：[10 英文基准数据集详解](10-英文基准数据集详解.md) ｜ 返回 [README](../README.md)
