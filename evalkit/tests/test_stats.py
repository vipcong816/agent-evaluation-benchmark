import unittest

import _path  # noqa: F401
from agent_eval.models import RunResult
from agent_eval.stats import (
    overall,
    pass_at_k,
    pass_caret_k,
    summarize,
    wilson_ci,
)


class TestPassK(unittest.TestCase):
    def test_pass_at_1_equals_success_rate(self):
        self.assertAlmostEqual(pass_at_k(4, 2, 1), 0.5)

    def test_pass_at_k_all_success(self):
        self.assertAlmostEqual(pass_at_k(4, 4, 4), 1.0)

    def test_pass_at_k_single_success(self):
        # 1 - C(3,4)/C(4,4) -> undefined branch: n-c < k -> 1.0? No:
        # n=4, c=1, k=4 -> n-c=3 < k=4 -> 1.0? That would be wrong; check:
        # draws of 4 from 4 runs must include the 1 success -> pass@4 = 1.0.
        self.assertAlmostEqual(pass_at_k(4, 1, 4), 1.0)

    def test_pass_at_k_typical(self):
        # n=10, c=5, k=3 -> 1 - C(5,3)/C(10,3) = 1 - 10/120
        self.assertAlmostEqual(pass_at_k(10, 5, 3), 1 - 10 / 120)

    def test_pass_caret_k_perfect(self):
        self.assertAlmostEqual(pass_caret_k(4, 4, 4), 1.0)

    def test_pass_caret_k_below_k_successes(self):
        self.assertAlmostEqual(pass_caret_k(4, 3, 4), 0.0)

    def test_pass_caret_k_typical(self):
        # n=4, c=2, k=2 -> C(2,2)/C(4,2) = 1/6
        self.assertAlmostEqual(pass_caret_k(4, 2, 2), 1 / 6)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            pass_at_k(0, 0, 1)
        with self.assertRaises(ValueError):
            pass_caret_k(4, 5, 2)


class TestWilson(unittest.TestCase):
    def test_bounds_inside_unit_interval(self):
        low, high = wilson_ci(0, 4)
        self.assertGreaterEqual(low, 0.0)
        self.assertLessEqual(high, 1.0)

    def test_contains_point_estimate(self):
        low, high = wilson_ci(2, 4)
        self.assertLessEqual(low, 0.5)
        self.assertGreaterEqual(high, 0.5)

    def test_zero_trials(self):
        self.assertEqual(wilson_ci(0, 0), (0.0, 1.0))


class TestSummarize(unittest.TestCase):
    def _result(self, task_id, success, score=1.0, tokens=100):
        return RunResult(
            task_id=task_id, trial_index=0, success=success, score=score,
            tokens_input=tokens, tokens_output=0, wall_time_s=1.0,
        )

    def test_groups_and_rates(self):
        results = [
            self._result("t1", True), self._result("t1", False),
            self._result("t1", True), self._result("t1", True),
        ]
        (stats,) = summarize(results, k=4)
        self.assertEqual(stats.trials, 4)
        self.assertEqual(stats.successes, 3)
        self.assertAlmostEqual(stats.pass_at_1, 0.75)
        self.assertAlmostEqual(stats.pass_caret_k, 0.0)  # 3 < k=4 -> 0
        self.assertAlmostEqual(stats.avg_tokens, 100.0)

    def test_overall_totals(self):
        results = [self._result("t1", True), self._result("t2", False)]
        totals = overall(results)
        self.assertEqual(totals["trials"], 2)
        self.assertEqual(totals["successes"], 1)
        self.assertAlmostEqual(totals["success_rate"], 0.5)


if __name__ == "__main__":
    unittest.main()
