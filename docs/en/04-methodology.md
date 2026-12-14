# 04 Evaluation Methodology

**English** | **[中文](../04-评测方法学.md)**

## 4.1 Outcome vs trajectory evaluation

| | Outcome eval | Trajectory eval |
| --- | --- | --- |
| What is scored | Final deliverable / environment end state | Quality of intermediate steps |
| Pros | Objective, automatable, tolerates equivalent paths | Attributable; catches "right answer, dangerous process" |
| Cons | Cannot locate failure causes | Reference trajectories punish valid alternatives |
| When to use | **Always do this first** | Safety audits, failure attribution, process compliance |

Consensus (Anthropic / LangChain / Langfuse alike):

1. **Grade the output, not the path** — do not hard-code "must call A before B";
2. Use trajectory checks for specific semantic dimensions: loop detection, tool appropriateness, grounding, false completion, goal completion;
3. For trajectory checks, use code for the rule-based parts (free, deterministic) and LLM judges only for the semantic parts.

## 4.2 The three grader types

### ① Deterministic code graders — use whenever possible

- Tests passing, database/filesystem reaching a goal state, exact answer match, JSON Schema validation, rule checks (forbidden API calls, loop detection).
- Pros: deterministic, free, instant. Cons: can only grade what is programmatically verifiable.

### ② LLM-as-a-Judge — the necessary choice for semantic dimensions

Common forms:

| Form | What it is | Best for |
| --- | --- | --- |
| Rubric scoring | Point-by-point scoring against a rubric | Open-ended output quality |
| Assertion checks | True/false verification of natural-language assertions ("the reply apologized") | Multi-dimensional compliance |
| Pairwise comparison | Pick the better of two outputs | A/B iteration |
| Reference comparison | Semantic equivalence to a reference solution | Known answer, open phrasing |
| Multi-judge consensus | Majority vote across judges/rounds | High-stakes decisions |

**Known biases (actively mitigate them)**:

- **Position bias**: in pairwise comparison, favoring the first/last option → run both orders;
- **Verbosity bias**: favoring longer answers → instruct the rubric to grade content, not length;
- **Drift**: the same judge shifts over time/model versions → pin the judge model version; regression-test regularly on a labeled set;
- **Self-preference**: judges favor outputs from their own model family → use a different-family judge or a mixed panel.

**Engineering best practices**:

1. **Split by dimension**: one judge call grades one dimension (grounding, tone, completeness separately) — never one prompt for ten criteria;
2. **Provide an "unknown" escape**: allow "insufficient evidence" instead of forcing a guess;
3. **Calibrate against humans**: measure judge accuracy / false-pass rate / ranking correlation on a human-labeled subset before trusting it;
4. **Aggregate multiple judging passes**: majority voting helps but with diminishing returns (EMNLP 2026 RUVERBENCH: even frontier models show substantial noise verifying rubrics in agentic scenarios);
5. **Track the false-pass rate**, not just overall agreement with humans — letting bad outputs through is the costliest error.

### ③ Human graders — the gold standard and the calibration source

- SME review, crowdsourcing, spot checks, blind A/B tests;
- Expensive and slow, unsuitable for full coverage; **their core value is calibrating LLM judges** and reviewing new product behaviors;
- Always report inter-annotator agreement (e.g., Cohen's κ) — otherwise the human labels themselves are not trustworthy.

## 4.3 Statistical rigor

- **Repetitions**: ≥4 independent runs per task; 8–10 for critical tasks;
- **Report pass@1 + pass^k + confidence intervals** — comparisons without intervals are meaningless;
- **Trial independence**: start each trial from a clean environment snapshot; shared residue (files, caches, git history) causes correlated failures and even cheating (a real case: an agent gained an unfair advantage by reading git history left by previous trials);
- **Diagnosing 0% pass rates**: pass@100 = 0% for a frontier model almost always signals a broken task/grader — check the task before blaming the model.

## 4.4 Offline vs online evaluation

| | Offline eval | Online eval |
| --- | --- | --- |
| Data | Fixed eval set | Live production traffic |
| Purpose | Iteration regression, release gating | Drift monitoring, discovering new failure modes |
| Methods | Benchmarks + self-built set + judges | Telemetry sampling, shadow mode, A/B tests |
| Risks | Distribution gap, overfitting the eval set | Judge cost, user impact |

**The loop**: online failure → human attribution → rewrite as an offline eval task → fix → regression guard. The eval set evolves continuously.

## 4.5 Task design (the most underestimated part)

Anthropic's task-quality checklist:

1. **Unambiguous**: everything the grader checks must be derivable from the task description (classic failure: the task asks for a script without specifying a file path, but the test looks at a specific path — the agent fails through no fault of its own);
2. **Reference solution required**: a known-working output that passes all graders. If the reference solution fails, the task or grader is misconfigured;
3. **Solvability check**: trial-run with an instruction-following agent to confirm it is completable;
4. **Cover the real distribution**: sample tasks from production logs instead of inventing them;
5. **Difficulty tiers**: easy tasks to catch regressions, hard tasks for discrimination.

## 4.6 Scoring multi-component tasks

- **Weighted sum**: grader scores combined with weights against a threshold — good for multi-dimensional quality;
- **All-must-pass (binary)**: every grader must pass — good for safety-critical tasks;
- **Hybrid**: hard gates (one-vote veto on safety) + weighted quality score.

For multi-subtask scenarios, always give **partial credit**: a support agent that completes "identify the problem + verify the customer" but fails the refund should score well above one that fails on turn one.

## 4.7 Production evals vs benchmarks

Benchmarks give "capability reference"; production evals keep "the business safe". Production evals additionally cover:

- How your specific tools/APIs misbehave (timeouts, empty results, rate limits);
- Your users' real expression distribution (dialects, typos, emotion);
- Your business red lines (compliance phrasing, amount caps);
- Meeting targets within cost and latency budgets.

Rule of thumb: **~70% of eval tasks from production failure cases and logs, ~30% adapted from public benchmarks**.

---

Previous: [03 Mainstream Benchmarks](03-mainstream-benchmarks.md) ｜ Next: [05 Tools & Frameworks](05-tools-and-frameworks.md) ｜ Back to [README](../../README.md)
