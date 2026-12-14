# 06 Challenges and Best Practices

**English** | **[中文](../06-挑战与最佳实践.md)**

## 6.1 Three structural threats (the "trilemma" from the 2026 survey)

Verification across 17 prominent benchmarks: none jointly controls all three, and 0/17 reports standardized run cost.

### ① Data contamination

- Public benchmark tasks leak into training corpora and inflate scores. Signal: the model reproduces the "reference solution" verbatim.
- Mitigations: private or dynamically generated tasks; tasks published after the model's knowledge cutoff; regular item refresh; extra trust in answer-server-isolated benchmarks (the GAIA model).

### ② Non-determinism

- Identical tasks end differently across runs; a single score may be noise.
- Mitigations: repeated runs + pass^k + confidence intervals; environment isolation; record and control sampling parameters such as temperature.

### ③ Execution cost

- A full eval sweep can cost hundreds to thousands of dollars and take hours — suppressing eval frequency.
- Mitigations: tiered evals (small set per commit, full set nightly); track cost-per-success; pre-filter with small models.

## 6.2 Benchmark wear-out

The typical benchmark lifecycle:

```
Released (high discrimination) → widely optimized against (score inflation) → contamination/saturation → defects exposed → deprecated → replaced
```

Documented cases:

- **SWE-bench Verified**: gold standard at release in 2024 → OpenAI stopped reporting it in 2026-02 (contamination + 59.4% of audited problematic tasks having tests that reject correct solutions);
- **SWE-bench Pro**: recommended for less than half a year before ~30% defective tasks were found and the recommendation was retracted in 2026-07;
- **GAIA**: GPT-4 scored 15% in 2023 → 94.35% in 2026; validation leaderboard closed.

**Response**: never make major decisions on a single benchmark; track official maintenance status; archive full trajectories of every eval run for later re-examination.

## 6.3 LLM-judge failure modes

| Failure mode | Symptom | Countermeasure |
| --- | --- | --- |
| Position bias | Pairwise comparison favors one position | Run both orders |
| Verbosity bias | Longer answers systematically score higher | Rubric explicitly excludes length |
| Drift | Scale shifts after judge model updates | Pin version + periodic regression on labeled set |
| Forced guessing | Judges decide despite insufficient evidence | Provide an "unknown" option |
| Batch interference | Grading many items in one call degrades quality | One call per item (RUVERBENCH: batching trades accuracy for efficiency) |
| False passes | Bad outputs get through | Calibrate on the false-pass rate, not overall agreement |

Core insight: **LLM-as-a-Judge relocates the evaluation problem rather than eliminating it.** Judges themselves must be evaluated (against human-labeled sets).

## 6.4 Environment noise and trial contamination

Real cases: in internal evals, an agent gained an unfair advantage by reading **git history left by previous trials**; multiple trials failed together because of shared CPU/memory limits (correlated failures invalidate confidence intervals).

Countermeasures:
- Start every trial from a clean snapshot (container/VM/database restore);
- Eliminate cross-trial network and filesystem residue;
- Track "environment failures" (timeouts, OOM) separately from "capability failures".

## 6.5 The benchmark-to-production gap

High benchmark scores ≠ production readiness. The gap comes from:

1. **Distribution shift**: benchmark tasks are clean and self-consistent; production inputs are messy, ambiguous, emotional;
2. **Tool differences**: production APIs time out, rate-limit, return dirty data;
3. **Reliability requirements**: benchmarks read pass@1, production needs pass^k;
4. **Cost constraints**: benchmarks don't count cost, production does;
5. **Safety & compliance**: benchmarks rarely test your business red lines.

Bridging tools: production failures flowing back into the eval set, shadow mode (new agent runs in parallel without taking effect), canary A/B, online sampled judging.

## 6.6 Practical checklist

### Building the eval set
- [ ] Task descriptions unambiguous: everything the grader checks is derivable from the description
- [ ] Every task has a reference solution that passes all graders
- [ ] Tasks cover the real distribution (~70% from production cases)
- [ ] Difficulty tiers: easy ones catch regressions, hard ones discriminate

### Running evals
- [ ] ≥4 independent trials per task, environments isolated
- [ ] Full trajectories logged (steps, tool calls, tokens, wall time)
- [ ] Report pass@1, pass^k, confidence intervals, and cost

### Graders
- [ ] Code grades whatever code can grade
- [ ] LLM judges split by dimension, have an "unknown" option, pinned versions
- [ ] Judges calibrated on a human-labeled set (watch the false-pass rate)
- [ ] Graders themselves versioned

### Avoiding self-deception
- [ ] Check benchmarks/tasks for contamination and saturation
- [ ] For 0%-pass tasks, suspect the task first
- [ ] Never decide on single-run scores; never compare scores across benchmarks
- [ ] Failure cases get human attribution and flow back into the eval set

## 6.7 Trends (as of 2026-12)

- **From static items to dynamic environments**: GAIA-2-style asynchronous environments and τ²-style dual control — closer to reality;
- **Reliability becomes first-class**: the pass^k idea is spreading; single-run success rates carry less and less weight;
- **Cost standardization**: run cost will enter official reporting (currently a 0/17 void);
- **Judge meta-evaluation**: benchmarks like RUVERBENCH that measure "how reliable are the judges" are emerging; judge calibration will become standard practice;
- **Production eval infrastructure**: evaluation is shifting from "paper benchmarks" to standardized, reliability-first, cost-aware engineering infrastructure.

---

Previous: [05 Tools & Frameworks](05-tools-and-frameworks.md) ｜ Next: [07 References](07-references.md) ｜ Back to [README](../../README.md)
