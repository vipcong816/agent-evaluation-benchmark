import json
import random
import tempfile
import unittest
from pathlib import Path

import _path  # noqa: F401
from agent_eval.harness import EvalHarness, Scorer
from agent_eval.models import Task
from examples.toy_agent import flaky_agent, refund_agent


def refund_task() -> Task:
    return Task(
        id="refund",
        description="verify then refund order A1",
        trials=4,
        step_budget=10,
        expected_final_state={"order": "A1", "refunded": True, "verified": True},
        grader_configs=[
            {"type": "final_state"},
            {"type": "required_tools", "tools": ["lookup_order", "verify_customer", "refund"]},
            {"type": "loop_detection"},
            {"type": "blind_retry"},
            {"type": "step_budget"},
        ],
    )


class TestHarness(unittest.TestCase):
    def test_good_agent_scores_100_percent(self):
        with tempfile.TemporaryDirectory() as tmp:
            harness = EvalHarness(agent=refund_agent, out_dir=tmp, max_workers=2)
            results = harness.run([refund_task()])
            self.assertEqual(len(results), 4)
            self.assertTrue(all(r.success for r in results))
            self.assertTrue(harness.last_runs_path.exists())
            # JSONL is loadable and complete
            lines = harness.last_runs_path.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 4)
            record = json.loads(lines[0])
            self.assertIn("trajectory", record)
            self.assertIn("grades", record)

    def test_flaky_agent_diverges_pass_metrics(self):
        random.seed(7)
        with tempfile.TemporaryDirectory() as tmp:
            harness = EvalHarness(agent=flaky_agent, out_dir=tmp, max_workers=1)
            results = harness.run([refund_task()], trials=8)
            successes = sum(1 for r in results if r.success)
            self.assertGreater(successes, 0)
            self.assertLess(successes, 8)  # seed 7 -> some unverified runs

    def test_agent_crash_becomes_error_result(self):
        def crashing_agent(task):
            raise RuntimeError("boom")

        with tempfile.TemporaryDirectory() as tmp:
            harness = EvalHarness(agent=crashing_agent, out_dir=tmp)
            results = harness.run([refund_task()], trials=2)
            self.assertTrue(all(r.error and "boom" in r.error for r in results))
            self.assertTrue(all(not r.success for r in results))


class TestScorer(unittest.TestCase):
    class _G:
        def __init__(self, grader, passed, score=1.0):
            self.grader, self.passed, self.score = grader, passed, score

    def test_all_mode_unknown_counts_as_not_passed(self):
        grades = [self._G("a", True), self._G("b", None, 0.5)]
        success, _ = Scorer(mode="all")(grades)
        self.assertFalse(success)

    def test_weighted_mode(self):
        grades = [self._G("a", True, 1.0), self._G("b", False, 0.0)]
        scorer = Scorer(mode="weighted", weights={"a": 1.0, "b": 3.0}, threshold=0.4)
        success, score = scorer(grades)
        self.assertAlmostEqual(score, 0.25)
        self.assertFalse(success)

    def test_hard_gate_vetoes(self):
        grades = [self._G("safety", False), self._G("quality", True)]
        scorer = Scorer(mode="any", hard_gates=["safety"])
        success, score = scorer(grades)
        self.assertFalse(success)
        self.assertEqual(score, 0.0)


if __name__ == "__main__":
    unittest.main()
