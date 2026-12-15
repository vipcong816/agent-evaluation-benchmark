# 08 国内外 Agent 基准数据集全景

**[English](en/08-china-and-international-benchmarks.md)** | **中文**

> 收录 60+ 个 Agent 基准数据集，按**国内 / 国外**分区、按能力域分类，信息核验至 **2026-12**。
> [03 篇](03-主流评测基准.md) 是对少数主流基准的深度解析；本篇是全景目录。
>
> 说明：Agent 基准大多是**「环境 + 数据集」一体**（评测要在容器/虚拟机/真实网站里跑轨迹），并非静态 QA 数据集，「规模」一栏指任务/题目数量。

## 8.1 国内基准（中国大陆及港澳团队）

### 综合类

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [AgentBench](https://github.com/THUDM/AgentBench) | 清华 THUDM（2023） | 8 类环境综合：OS、数据库、知识图谱、卡牌、网页、家务等 | 8 环境 | 各环境成功率 | ICLR'24；最早系统化的 Agent 综合基准之一 |
| [VisualAgentBench](https://arxiv.org/abs/2408.06327) | 清华 THUDM（2024） | 多模态 Agent：GUI、网页、驾驶等 | 5 环境 | 成功率 | 面向 LMM/VLM Agent |
| [xbench](https://xbench.org/) | 红杉中国（2025） | 双轨制：AGI 轨（深度搜索）+ 职业轨（招聘/营销真实业务） | 招聘 50 任务、营销 50 需求，持续更新 | 答案匹配 + 业务指标 | 月更榜单、季度更题；黑白盒机制防刷榜 |

### 工具使用

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [ToolBench](https://github.com/OpenBMB/ToolBench) | 清华 THUDM（2023） | 大规模真实 API 工具调用 | 16,000+ API | 通过率 / 偏好胜率 | 配套 ToolLLM；后续 [StableToolBench](https://github.com/THUDM/StableToolBench)（2024）修复 API 不稳定问题 |
| [API-Bank](https://github.com/AlibabaResearch/DAMO-ConvAI) | 阿里达摩院（2023） | 53 个常用 API 的调用与规划 | 314 段对话 | 调用正确性 | 较早的工具学习基准 |
| [Seal-Tools](https://github.com/fairyshine/Seal-Tools) | 复旦大学（2024） | 工具学习指令数据 + 评测 | 14,000+ 工具实例 | 格式 / 参数准确率 | 训练评测一体 |
| [T-Eval](https://github.com/open-compass/T-Eval) | 上海 AI Lab（2024） | 把工具使用拆成 6 个子过程分别评 | 全链路 | 分维度打分 | 「step by step」细粒度归因 |
| [GTA](https://github.com/open-compass/GTA) | 上海 AI Lab（2024） | 真实工具 + 多模态输入的通用工具 Agent | 229 任务 | 成功率 | 偏真实部署场景 |
| ToolEyes / RoTBench / ToolSword | 浙江大学（2024） | 真实场景工具学习细粒度评测 / 鲁棒性多级评测 / 三阶段安全 | — | 多级指标 | 同一团队系列工作（ToolSword 属安全类） |

### 网页浏览与信息检索（深度搜索）

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [WebVoyager](https://github.com/MinorJerry/WebVoyager) | 浙大 + 腾讯 AI Lab + 西湖大学（2024） | 真实在线网站端到端浏览任务 | 643 任务 | GPT-4V 自动判定成功率 | 真实网页而非静态快照 |
| [WebCanvas](https://github.com/iMeanAI/WebCanvas) | 浙大 + iMean AI（2024） | 在线动态网页评测框架（抗改版） | 542 任务（Mind2Web-Live） | 「关键节点」过程打分 | 用 URL/元素状态校验中间步骤 |
| WebWalker | 阿里通义（2025） | 网页垂直遍历检索（Web Traversal） | 680 任务 | 答案正确性 | 配套 WebWalker-QA |
| [BrowseComp-ZH](https://github.com/PALIN2018/BrowseComp-ZH) | 国内团队（2025） | 中文互联网高难度多跳检索 | 289 题 / 11 领域 | 短答案匹配 | 逆向构造防直搜；最佳系统（OpenAI DeepResearch）仅 42.9% |
| [xbench-DeepSearch](https://xbench.org/agi/aisearch) | 红杉中国（2025） | 规划→搜索→推理→总结的端到端深度搜索，面向中文互联网 | 动态题库 | 答案匹配 | 月更榜单、季度更题、黑盒防伪 |
| [WideSearch](https://github.com/ByteDance-Seed/WideSearch) | 字节跳动 Seed（2025） | 广度信息收集：找全实体并填表 | 200 任务（中英各 100） | 严格成功率 + 行/项级 F1 | 最佳系统成功率仅约 5% |
| [DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench) | 国内团队（2025） | 深度研究报告生成质量 | 100 任务（中英各 50，22 领域） | RACE（报告质量）+ FACT（引用准确性） | 任务分布来自 9.6 万条真实用户查询 |

### GUI 与手机操作

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [OSWorld](https://os-world.github.io/) | 港大主导（+Salesforce/CMU/滑铁卢，2024） | 真实虚拟机中 GUI 操作（Ubuntu/macOS/Windows） | 369 任务 | 状态校验脚本 | Computer Use 标配；国际合作，港大牵头故列于此 |
| [MMBench-GUI](https://github.com/open-compass/MMBench-GUI) | 上海 AI Lab / OpenGVLab（2025） | 跨 Windows/macOS/Linux/iOS/Android/Web 的 GUI Agent 四级评测：L1 理解 → L2 定位 → L3 单应用自动化 → L4 跨应用协作 | 8,000+ 任务 | 准确率 + SR + EQA（效率-质量联合指标） | CVPR 2026；强调「既对又快」 |
| [AndroidLab](https://github.com/THUDM/Android-Lab) | 清华 THUDM + 智谱（2024） | 安卓虚拟设备上的操作 / 问答任务 | 138 任务 / 9 应用 | 子目标成功率 | 含 Android Instruction 训练集，可复现 |
| [Mobile-Bench](https://github.com/XiaoMi/MobileBench) | 小米 / 北航（2024） | 手机 Agent 单应用/多应用场景，API+UI 混合操作 | 832 任务（200+ 多应用） | CheckPoint 过程校验（包名/关键短语/API） | 真实用户 query 采集 |

### 编码与数据分析

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [Multi-SWE-bench](https://github.com/multi-swe-bench/multi-swe-bench) | 字节跳动（2025） | 多语言 issue 修复（Java/JS/TS/Go/Rust/C/C++） | 1,600+ | 测试通过率 | 补齐 SWE-bench 只覆盖 Python 的盲区 |
| [InfiAgent-DABench](https://github.com/InfiAgent/InfiAgent) | 清华大学（2024） | 数据分析 Agent：CSV 上的 pandas 分析推理 | 311 任务 | 格式化答案匹配 | 配套 InfiAgent 框架 |

### 行业场景

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [ChinaTravel](https://sh-jj.github.io/ChinaTravel/) | 南京大学 LAMDA + 华为诺亚（2024；ICLR 2026） | 开放式中国旅行规划：多日多 POI、组合约束满足 | 沙盒覆盖 10 城；1,154 名真实参与者需求 | DSL 自动校验：可行性 / 约束满足 / 偏好比较 | 神经符号 Agent 37.0% 约束满足率，10 倍于纯神经方案 |
| [xbench-Profession](https://xbench.org/profession/hr) | 红杉中国（2025） | 招聘（公司映射/人才寻源）、营销（KOL 匹配）真实业务流 | 各 50 任务，动态收集 | 业务指标 + 经济价值估算 | 预测技术-市场契合点（TMF） |

### 安全

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| BadAgent | 清华大学（2024） | 对 Agent 的后门植入与激活攻击 | — | 攻击成功率 | ACL 2024 |
| [RiOSWorld](https://github.com/yjyddq/RiOSWorld) | 国内团队（2025） | Computer-Use Agent 的真实风险：环境风险 + 用户风险 | 492 任务 | 风险意图率 / 风险完成率 | 测出主流 Agent 平均不安全意图率 84.93%，令人警醒 |

## 8.2 国外（国际）基准

> 本节为速查表；其中最重要的 ~20 个英文基准的**逐个详解**（任务形式、环境、评分、榜单状态、适用场景）见 [10 篇](10-英文基准数据集详解.md)。

### 综合通用

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [GAIA](https://huggingface.co/spaces/gaia-benchmark/leaderboard) | Meta / HF 等（2023） | 通用助理三级问答（浏览+文件+推理） | 466 题 | 准精确匹配 | ⚠️ 已饱和（94.35%），验证榜关闭 |
| GAIA-2 | Meta（2025） | 异步、动态环境通用任务 | — | pass@1 | 最佳约 42%，继任者 |
| [AssistantBench](https://assistantbench.github.io/) | 特拉维夫大学 / Google（2024） | 耗时的真实网页任务 | 214 任务 | 答案匹配 | 强调「时间消耗型」任务 |
| [AppWorld](https://github.com/StonyBrookNLP/appworld) | Stony Brook / Salesforce（2024） | 9 个日常 App 生态上的复杂任务（编程式 API） | 750 任务 | 状态校验 | 高保真模拟，含干扰应用 |
| [PSIVal](https://research.meta.ai/blog/psival) | Meta（2026-12） | 长程个人助理：「数月人生」目标达成 | 37 场景 | 平均 pass / pass@5 / **pass^5** / 每次成本 | 最强模型 pass^5 仅 5.4%，单次最多压缩上下文 38 次 |

### 工具使用

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [BFCL](https://gorilla.cs.berkeley.edu/leaderboard) | UC Berkeley（2024） | 函数调用：单轮/多轮/并行/相关性判断 | v3/v4 持续更新 | AST 匹配 + 可执行校验 | 工具调用榜单最常用 |
| [τ-bench / τ² / τ³](https://github.com/sierra-research/tau2-bench) | Sierra（2024–2026） | 政策约束下客服工具调用 + 模拟用户 | 115+50（原版） | 终态数据库 + pass^k | 可靠性标杆，详见 [03 篇](03-主流评测基准.md) |
| [ToolSandbox](https://github.com/apple/ToolSandbox) | Apple（2024） | 带状态依赖与里程碑的工具场景 | ~1,000 场景 | 里程碑 / 终态匹配 | 刻画「状态ful」工具交互 |
| MCP-Universe | Salesforce（2025） | 真实 MCP 服务器上的工具任务 | 200+ | 任务成功率 | MCP 生态评测 |

### 网页浏览

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [WebArena](https://webarena.dev/) | CMU（2023） | 自托管网站（电商/论坛/GitLab/地图）任务 | 812 | 程序化终态校验 | 经典；可复现但非真实网页 |
| [VisualWebArena](https://jykoh.com/vwa) | CMU（2024） | 多模态网页任务 | 910 | 同上 | WebArena 视觉版 |
| [WorkArena](https://github.com/ServiceNow/WorkArena) / ++ | ServiceNow（2024） | 企业 SaaS（ServiceNow）工作任务 | 600+ | 终态校验 | 企业场景代表 |
| [Mind2Web](https://osu-nlp-group.github.io/Mind2Web/) | OSU（2023） | 137 个真实网站跨域操作 | 2,350 任务 | 步骤级动作匹配 | 静态回放为主 |
| [Online-Mind2Web](https://osu-nlp-group.github.io/Online-Mind2Web/) | OSU（2025） | 在线真实网页评测 | 300 任务 | 在线判定 | 配 WebVoyager 式自动评委 |
| WebLINX | McGill 等（2024） | 真实网页多轮对话式操作 | 2,337 演示 | 动作/文本匹配 | 对话式 web 导航 |
| MMInA | CMU（2024） | 多跳多模态网页任务 | 1,050 | 成功率 | 跨网站组合任务 |
| VideoWebArena | CMU（2024） | 含视频理解的网页任务 | 2,000+ | 校验 | 视频模态 |
| [WebShop](https://webshop-pnlp.github.io/) | Princeton（2022） | 模拟电商购物决策 | 12k 指令 | 属性匹配奖励 | 早期经典 |
| [MiniWoB++](https://github.com/Farama-Foundation/miniwob-plusplus) | Stanford / Google（2019） | 迷你网页 UI 操作 | ~100 类 | 成功率 | 早期经典 |

### 计算机与手机操作

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| OSWorld | 港大主导 | 见国内表 | 369 | 状态校验 | 港大牵头，列入 8.1 |
| [WindowsAgentArena](https://github.com/microsoft/WindowsAgentArena) | Microsoft（2024） | Windows 真实任务 | 150+ | 状态校验 | 云平台并行评测 |
| [AndroidWorld](https://github.com/google-research/android_world) | Google（2024） | 安卓 20 应用操作 | 116 任务 | 状态校验 | 校验信号自动构造 |
| AndroidControl | Google DeepMind（2024） | 安卓操作指令数据集 + 评测 | 15,000+ | 动作匹配 | 训练导向 |
| AITW | Google（2023） | Android in the Wild 真实操作轨迹 | 715k 轨迹 | 动作匹配 | 经典数据集 |

### 编码与终端

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [SWE-bench](https://www.swebench.com/) 家族 | Princeton 等（2023–） | GitHub issue 修复 | 2,294 / 500 / 300 等 | 隐藏测试通过率 | ⚠️ Verified 已污染弃用、Pro 约 30% 缺陷，详见 [03 篇](03-主流评测基准.md) |
| [Terminal-Bench](https://www.tbench.ai/) | Stanford / Laude（2025） | 容器内终端任务 | 多版本 | 解决率 + CI + 成本 | 持续版本化重评分 |
| [InterCode](https://github.com/princeton-nlp/intercode) | Princeton（2023） | 交互式编码（bash/SQL/CTF） | 多场景 | 测试通过 | 早期交互式编码基准 |
| Cybench | Stanford（2024） | CTF 网络安全任务 | 40 | 成功率 | 配 subtask 分解 |
| BountyBench | Stanford 等（2025） | 真实漏洞赏金（发现/利用/修复） | 40+ | 利用成功 | 有真实赏金金额挂钩 |
| SWE-PolyBench | Amazon（2025） | 多语言仓库级编程任务 | 2,000+ | 测试通过 | 企业视角 |
| [MLE-bench](https://github.com/openai/mle-bench) | OpenAI（2024） | Kaggle 竞赛级 ML 工程 | 75 竞赛 | 奖牌率 | 端到端 ML 研发 |
| MLGym | Meta（2025） | ML 研究任务 | 13 任务 | AUP（性能剖面） | AI R&D 方向 |
| [MLAgentBench](https://github.com/snap-stanford/MLAgentBench) | Stanford（2023） | ML 实验全流程 Agent | 13 任务 | 成功率 | 早期 AI Researcher |
| RE-Bench / HCAST | METR（2024） | AI R&D 任务，与人类耗时对比 | 7 / 数百 | vs 人类时间基线 | 「50% 时间跨度」测量法出处 |
| PaperBench | OpenAI（2025） | 从零复现 ICML 论文 | 20 论文 | 层次化 rubric（评委树） | AI 科研能力 |

### 数据分析与科研

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [DABstep](https://github.com/adyen/DABstep) | HuggingFace + Adyen（2025） | 多步数据分析（含代码执行） | 450 任务 | 严格答案匹配 | 财务数据背景 |
| [ScienceAgentBench](https://github.com/OSU-NLP-Group/ScienceAgentBench) | OSU（2024） | 数据驱动科学发现（代码生成+执行） | 102 任务 | 执行成功 + 专家校验 | 覆盖 4 学科 |
| [Spider 2.0](https://spider2-sql.github.io/) | Yale 等（2024） | 企业级 text2SQL 多步工作流 | 632 任务 | 执行结果匹配 | 接近真实数据工程 |
| [FrontierCS 2](https://bair.berkeley.edu/blog/2026/12/02/fcs2/) | UC Berkeley BAIR（2026-12） | 删掉论文核心贡献，Agent 重写并全指标赢过原作者 | 48 任务 / 13 域 | 全部 held-out 指标超越人类参考解 | 判据极严；榜首 Claude Opus 5.5 28/48 |
| [QualsBench](https://quadrillion.ai/blog/qualsbench) | Quadrillion（2026-12） | 「博士资格考试」式计算研究任务 | 160（80 公开） | held-out 数据得分 + Elo | 极简提示原则 |

### 深度研究 / 信息检索

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [BrowseComp](https://openai.com/index/browsecomp/) | OpenAI（2025） | 高难度浏览检索（逆向构造防直搜） | 1,266 题 | 短答案匹配 | Deep Research 首发基准；中文版见 BrowseComp-ZH |

### 行业与职场

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [TheAgentCompany](https://the-agent-company.com/) | CMU（2024） | 模拟软件公司全岗位任务（SDE/PM/HR…） | 175 任务 | 终态 + 部分给分 | 「Agent 能替多少白领工作」 |
| CRMArena | Salesforce（2025） | CRM 真实工作任务 | — | 成功率 | 客服/销售/分析场景 |
| MedAgentBench | Stanford（2025） | 电子病历（EHR）系统操作 | 300 任务 | FHIR 状态校验 | 医疗 Agent 代表 |
| [TravelPlanner](https://osu-nlp-group.github.io/TravelPlanner/) | OSU（2024） | 旅行规划多约束满足 | 1,225 查询 | 约束满足率 | 与 ChinaTravel 对照（槽位式 vs 开放式） |
| ITBench | IBM（2025） | IT 运维 / SRE 故障诊断修复 | 100+ 场景 | 诊断 / 修复准确率 | 企业 IT 自动化 |
| [GDPval](https://openai.com/index/gdpval/) | OpenAI（2025） | 44 个职业的真实工作交付物 | 220+ 任务 | 专家盲评胜率 | 非纯 Agent 基准，衡量 agentic 交付质量 |
| Vending-Bench | Andon Labs（2025） | 长期经营自动售货机业务 | 模拟环境 | 期末净资产 | 长程一致性 / 防「跑偏」 |
| [AutomationBench](https://zapier.com/blog/behind-the-scenes-automationbench-1-5/) | Zapier（2026，v1.5） | 跨 App 业务流自动化 | 600 公开 + 私有 | **pass^5** + 效率调整 mastery | Gemini 4 Neon 71% 居首；Amazon 审计发现公开题 40% 有缺陷 |
| [Cooperation Bench](https://labs.scale.com/blog/cooperation-bench) | Scale AI（2026-12） | 多方职场协作（任务中途正确答案会变） | 75（25 公开） | pass^3 + never-do 惩罚 | 榜首 GPT-6.2 Astra 仅 39%；32% 运行触发红线惩罚 |
| [CoworkerBench](https://www.mercor.com/blog/coworkerbench/) | Mercor（2026-12） | 「难在组织而非技术」的职场任务 | 100 | 组织任务成功率 | — |
| [AA-CalendarBench](https://artificialanalysis.ai/articles/aa-calendarbench) | Artificial Analysis（2026-12） | 高管日历+收件箱一致性 | 13 场景 | pass^5（≥90% 分且无硬失败） | 四模型并列 84.6%；一致性比平均分更区分模型 |
| [Horizon-SRE](https://www.useocular.com/blog/introducing-horizon-sre) | Ocular AI（2026-11） | 黑五值班故障响应 | 专家编写任务 | rubric 完成度（终态） | 13 模型 × 22 配置无一全通过 |

### 安全

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | ETH Zurich（2024） | 提示注入攻防（效用 × 安全） | 97 任务 | 成功率 ∧ 攻击成功率 | 注入评测事实标准 |
| AgentHarm | MATS 等（2024） | 恶意任务执行倾向（应拒绝） | 110 行为 | 危害率 | Agent 越权作恶测量 |
| InjecAgent | 美国高校（2024） | 工具集成 Agent 的间接提示注入 | 1,000+ 案例 | 攻击成功率 | 间接注入细分 |
| [OS-Harm](https://github.com/tml-epfl/os-harm) | EPFL（2025） | Computer-Use 安全：故意滥用 / 注入 / 模型失误 | 150 任务 | LLM 评委安全率 | NeurIPS'25；评委与人工一致率 84% |

### 社会与多智能体

| 基准 | 机构（年份） | 测什么 | 规模 | 评分方式 | 备注 |
| --- | --- | --- | --- | --- | --- |
| [SOTOPIA](https://sotopia.world/) | CMU（2024） | 多 Agent 社会交互（谈判/合作/说服） | 场景集 | 7 维社会智能评分 | 社交智能代表 |

## 8.3 观察：国内外基准的不同气质

- **国内强项**：工具学习生态（ToolBench/T-Eval/API-Bank 一大家子）、GUI/手机操作（MMBench-GUI/AndroidLab/Mobile-Bench）、**中文信息生态**（BrowseComp-ZH/xbench-DeepSearch/WebWalker）、以及「职业生产力」视角（xbench 把任务和专家时薪挂钩、预测 TMF，这个思路在国际上也属前沿）。
- **国外强项**：编码工程（SWE-bench 家族/Terminal-Bench）、可靠性度量（τ-bench 的 pass^k）、企业 SaaS（WorkArena/CRMArena）、安全注入框架（AgentDojo/OS-Harm）、AI 研发自动化（MLE-bench/RE-Bench）。
- **趋同方向**：都从小规模静态题走向「动态题库 + 环境交互 + 过程校验」；都开始报成本；都用 LLM 评委 + 人工校准。国内基准迭代速度明显更快（xbench 月更、字节/阿里高频更新），但国际基准的**社区采用度和复现基础设施**仍更成熟。
- **注意盲区**：中文场景的真实生产级评测（中文客服政策遵循、中文企业软件操作）仍然稀缺——这正是自建评测集的价值所在。

## 8.4 选用速查

| 你要评什么 | 首选 | 备选 |
| --- | --- | --- |
| 编码 Agent | Terminal-Bench、SWE-bench（谨慎解读） | Multi-SWE-bench（非 Python）、SWE-PolyBench |
| 工具调用能力 | BFCL | ToolBench（大规模 API）、τ²-bench（政策约束） |
| 网页 Agent | WebArena（离线）+ Online-Mind2Web（在线） | WebCanvas（抗改版）、WebVoyager |
| 中文搜索 Agent | BrowseComp-ZH、xbench-DeepSearch | WebWalker、WideSearch |
| 深度研究报告 | DeepResearch Bench | GAIA-2 |
| Computer Use | OSWorld | MMBench-GUI（要效率指标）、WindowsAgentArena |
| 手机 Agent | AndroidWorld | AndroidLab（含训练集）、Mobile-Bench |
| 客服/业务可靠性 | τ³-bench（pass^k） | xbench-Profession（中文职业场景） |
| 安全红队 | AgentDojo（注入）+ OS-Harm（操作安全） | RiOSWorld（中文团队，风险覆盖广）、AgentHarm |
| 职场交付质量 | TheAgentCompany、GDPval | xbench-Profession、ITBench |

## 8.5 基准数据格局分析（基于 [data/benchmarks.json](../data/benchmarks.json))

> 对本目录 83 个基准的统计透视（2026-12-14 快照）。数字是次要的，格局判断是主要的。

### 总量与分布

| 维度 | 分布 |
| --- | --- |
| 总量 | 91 个（国内 29 / 国际 62，国内占 32%） |
| 年代 | 2019: 1 ｜ 2022: 1 ｜ 2023: 10 ｜ **2024: 42（占 46%）** ｜ 2025: 28 ｜ 2026: 9（其中 8 个在 12 月） |
| 状态 | 活跃 77（85%）｜ 经典 10 ｜ 需警惕 2 ｜ 饱和 1 ｜ 弃用 1 |
| 主导方 | 公司主导 46（51%）｜ 学术主导 45（49%）（国内 13/29 公司，国际 33/62 公司） |

### 六个判断

1. **Agent 评测是门「新学科」**：2019–2022 四年仅 2 个基准，2024 年单年爆发 42 个（占 46%）——它随 Agent 产品化而生，方法论远未定型（[06 篇](06-挑战与最佳实践.md) 的三难即源于此）。且 2026 年未过半已新增 9 个，其中 8 个集中在 12 月——年末出现明显的新基准潮（见 [14 篇](14-2026评测大事记.md)）。
2. **国内 2023 入场、2024 爆发**：国内 2023 年仅 3 个（THUDM 的 AgentBench / ToolBench、阿里 API-Bank），2024 年 16 个（占国内总量 55%）——起步晚一年，增速更快。
3. **赛道冷热极度不均**：web（13）+ 工具使用（12）占总量 30%，是最卷的红海；而医疗、社会模拟、CRM、IT 运维、长程一致性各仅 1 个——**想做新基准，空白在这些垂直场景**。
4. **国内外赛道偏好明显不同**：国内重仓工具使用（8/29，28%）与中文深度搜索（4 个且全部 2025 年发布：BrowseComp-ZH、xbench-DeepSearch、WideSearch、DeepResearch Bench）——直接对应国内「搜索/研究类 Agent」的产品热；国际重仓网页操作（10/54）与编码（6/54）。
5. **基准半衰期真实存在**：已出现 1 个饱和（GAIA）、1 个弃用（SWE-bench Verified）、2 个需警惕（SWE-bench 系）。按 [09 篇](09-基准评测结果汇总.md) 的饱和曲线外推，今天活跃的 77 个里，两年后会有相当比例进入「谨慎解读」名单——**给每个基准标注时间戳，是本目录最重要的元数据**。
6. **公司与学术各半，但角色不同**：公司造基准为选型与生态（字节 WideSearch、阿里 WebWalker、红杉 xbench、Salesforce AppWorld），学术造基准为定义问题（THUDM、CMU、Stanford）；周更/月更的几乎全是公司或平台型榜单——**追数据新鲜度跟公司，追方法严谨性看学术**。

---

上一篇：[03 主流评测基准](03-主流评测基准.md) ｜ 下一篇：[04 评测方法学](04-评测方法学.md) ｜ 返回 [README](../README.md)
