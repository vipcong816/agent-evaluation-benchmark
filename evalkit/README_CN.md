# evalkit — 极简 Agent 评测工具包

**[English](README.md)** | **中文**

零依赖（核心只用标准库）、框架无关的评测工具包，把 [`docs/`](../docs/01-评测概述.md) 里的方法论变成可运行代码：

- **确定性评分器优先**——终态子集匹配、精确/正则匹配、循环检测、盲目重试检测、步数预算、工具黑/白名单（docs 04/05）;
- **规矩的 LLM 评委**——按维度逐一打分、留 `"unknown"` 逃生选项、多轮多数投票、评委版本锁定（docs 04/06）;
- **可靠性统计**——无偏 `pass@k`、τ-bench 的 `pass^k`、Wilson 置信区间、成本记账（docs 02）;
- **运行框架 + 报告**——每任务 N 次独立试验、并发执行、增量 JSONL 落盘、带失败归因的 Markdown 报告（docs 01/05）。

## 安装与运行（Python ≥ 3.10）

```bash
# 核心零依赖；只有读 YAML 任务文件需要 pyyaml
pip install pyyaml   # 可选

# 离线跑通示例（内置玩具 Agent，不需要任何 API key）
cd evalkit
PYTHONPATH=src python -m agent_eval run --tasks examples/tasks.yaml --agent examples.toy_agent:refund_agent
# Windows PowerShell：$env:PYTHONPATH="src"; python -m agent_eval run ...
```

输出（节选）:

```
| Task       | Trials | pass@1 | 95% CI          | pass^4 | Score | Avg tokens |
| refund-001 | 4      | 100.0% | [51.0%, 100.0%] | 100.0% | 1.00  | 563        |
```

## 接入你自己的 Agent

Agent 就是任意可调用对象 `(Task) -> Trajectory`——把 LangGraph、AutoGen 或裸 API 循环包一层即可：

```python
from agent_eval import EvalHarness, Task, Trajectory
from agent_eval.graders.llm_judge import RubricJudge   # 需要 API key（见下）

def my_agent(task: Task) -> Trajectory:
    traj = ...            # 你的 agent 主循环
    traj.metadata["final_state"] = {"db_row_1": "..."}  # 暴露环境终态
    return traj

harness = EvalHarness(
    agent=my_agent,
    graders=[RubricJudge(passes=2)],   # 语义维度，多数投票
    out_dir="runs",
)
results = harness.run(tasks, trials=4)  # 永远至少 4 次试验
```

评委端点（任意 OpenAI 兼容 API——OpenAI、DeepSeek、Qwen、vLLM……):

```bash
export AGENT_EVAL_JUDGE_BASE_URL=https://api.openai.com/v1
export AGENT_EVAL_JUDGE_API_KEY=sk-...
export AGENT_EVAL_JUDGE_MODEL=gpt-4o-mini   # 锁定版本！
```

## 任务文件（YAML 或 JSON）

```yaml
tasks:
  - id: refund-001
    description: "先核验客户身份，再给订单 A1 退款（政策：退款前必须核验）。"
    trials: 4
    step_budget: 10
    expected_final_state: {order: A1, refunded: true, verified: true}
    grader_configs:
      - type: final_state            # 对 trajectory.metadata["final_state"] 做子集匹配
      - type: required_tools
        tools: [lookup_order, verify_customer, refund]
      - type: loop_detection
      - type: blind_retry
      - type: step_budget
```

评分器类型：`final_state`、`exact_match`、`regex_match`（配 `pattern`)、`loop_detection`、`blind_retry`、`step_budget`（配 `budget`)、`tool_blacklist`（配 `tools`)、`required_tools`（配 `tools`)。

## 目录结构

```
evalkit/
├── src/agent_eval/
│   ├── models.py          # Task / Trajectory / Step / ToolCall / GradeResult / RunResult
│   ├── graders/
│   │   ├── deterministic.py  # 终态、匹配、循环、重试、预算、工具名单
│   │   └── llm_judge.py      # RubricJudge：分维度、unknown 逃生、多数投票
│   ├── stats.py           # pass@k、pass^k、Wilson CI、任务/总体汇总
│   ├── harness.py         # EvalHarness（试验、并发、JSONL）+ Scorer（all/any/weighted + 硬门槛）
│   ├── report.py          # Markdown 报告 + 失败归因
│   └── cli.py             # run / report 子命令
├── examples/              # 离线玩具 Agent + 示例任务集
└── tests/                 # 39 个单元测试（标准库 unittest）
```

## 设计原则（来自 docs)

1. **评产出、不评路径**——只有真正必需的步骤才用轨迹匹配；
2. `passed=None` 表示 **unknown**——评委永远允许说"证据不足"，绝不硬猜；
3. 报告 **pass@1 + pass^k + 95% CI + 成本**——绝不只看单次分数；
4. **锁定评委模型版本**、评分器版本化——否则历史分数不可比；
5. 完整轨迹落盘 JSONL，失败可归因。

## 测试

```bash
cd evalkit
python -m unittest discover -s tests -v   # 39 个测试，零依赖
```

许可证：CC BY 4.0（与本仓库一致）。
