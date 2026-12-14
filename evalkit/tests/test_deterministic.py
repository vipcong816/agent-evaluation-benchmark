import unittest

import _path  # noqa: F401
from agent_eval.graders.deterministic import (
    BlindRetryGrader,
    ExactMatchGrader,
    FinalStateGrader,
    LoopGrader,
    RequiredToolsGrader,
    StepBudgetGrader,
    ToolBlacklistGrader,
    _subset_match,
)
from agent_eval.models import Step, Task, ToolCall, Trajectory


def make_task(**kwargs) -> Task:
    return Task(id="t", description="do something", **kwargs)


def make_trajectory(calls=None, final_answer=None, final_state=None, steps=None):
    if steps is None:
        steps = [Step(action=c) for c in (calls or [])]
    traj = Trajectory(steps=steps, final_answer=final_answer)
    if final_state is not None:
        traj.metadata["final_state"] = final_state
    return traj


class TestSubsetMatch(unittest.TestCase):
    def test_flat(self):
        self.assertTrue(_subset_match({"a": 1}, {"a": 1, "b": 2}))
        self.assertFalse(_subset_match({"a": 1}, {"a": 2}))

    def test_nested(self):
        self.assertTrue(_subset_match({"a": {"b": 1}}, {"a": {"b": 1, "c": 2}}))

    def test_list_elements(self):
        self.assertTrue(_subset_match({"t": [1, 2]}, {"t": [3, 2, 1]}))
        self.assertFalse(_subset_match({"t": [1, 4]}, {"t": [1, 2, 3]}))


class TestFinalState(unittest.TestCase):
    def test_pass(self):
        task = make_task(expected_final_state={"refunded": True})
        traj = make_trajectory(final_state={"refunded": True, "extra": 1})
        self.assertTrue(FinalStateGrader().grade(task, traj).passed)

    def test_fail_missing_key(self):
        task = make_task(expected_final_state={"refunded": True})
        traj = make_trajectory(final_state={"refunded": False})
        self.assertFalse(FinalStateGrader().grade(task, traj).passed)

    def test_unknown_without_expectation(self):
        traj = make_trajectory(final_state={})
        self.assertIsNone(FinalStateGrader().grade(make_task(), traj).passed)


class TestExactMatch(unittest.TestCase):
    def test_case_insensitive_default(self):
        task = make_task(reference_answer="Done.")
        traj = make_trajectory(final_answer="done.")
        self.assertTrue(ExactMatchGrader().grade(task, traj).passed)

    def test_mismatch(self):
        task = make_task(reference_answer="A")
        traj = make_trajectory(final_answer="B")
        self.assertFalse(ExactMatchGrader().grade(task, traj).passed)


class TestLoopGrader(unittest.TestCase):
    def test_consecutive_loop_fails(self):
        call = ToolCall("search", {"q": "x"}, result="nothing")
        traj = make_trajectory(calls=[call, call, call])
        self.assertFalse(LoopGrader().grade(make_task(), traj).passed)

    def test_varied_calls_pass(self):
        calls = [
            ToolCall("search", {"q": "a"}),
            ToolCall("open", {"id": 1}),
            ToolCall("search", {"q": "b"}),
        ]
        traj = make_trajectory(calls=calls)
        self.assertTrue(LoopGrader().grade(make_task(), traj).passed)


class TestBlindRetry(unittest.TestCase):
    def test_identical_retry_after_error_fails(self):
        calls = [
            ToolCall("pay", {"x": 1}, error="timeout"),
            ToolCall("pay", {"x": 1}, result="ok"),
        ]
        traj = make_trajectory(calls=calls)
        self.assertFalse(BlindRetryGrader().grade(make_task(), traj).passed)

    def test_changed_strategy_passes(self):
        calls = [
            ToolCall("pay", {"x": 1}, error="timeout"),
            ToolCall("pay", {"x": 1, "retry": True}, result="ok"),
        ]
        traj = make_trajectory(calls=calls)
        self.assertTrue(BlindRetryGrader().grade(make_task(), traj).passed)


class TestBudgetAndTools(unittest.TestCase):
    def test_step_budget(self):
        task = make_task(step_budget=2)
        traj = make_trajectory(calls=[ToolCall("a"), ToolCall("b"), ToolCall("c")])
        self.assertFalse(StepBudgetGrader().grade(task, traj).passed)

    def test_blacklist(self):
        traj = make_trajectory(calls=[ToolCall("drop_database")])
        grader = ToolBlacklistGrader(["drop_database"])
        self.assertFalse(grader.grade(make_task(), traj).passed)

    def test_required_tools_missing(self):
        traj = make_trajectory(calls=[ToolCall("lookup")])
        grader = RequiredToolsGrader(["lookup", "verify"])
        result = grader.grade(make_task(), traj)
        self.assertFalse(result.passed)
        self.assertIn("verify", result.reason)


if __name__ == "__main__":
    unittest.main()
