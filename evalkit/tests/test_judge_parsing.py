import unittest

import _path  # noqa: F401
from agent_eval.graders.llm_judge import parse_verdict


class TestParseVerdict(unittest.TestCase):
    def test_clean_json(self):
        out = parse_verdict('{"verdict": "pass", "score": 0.9, "reason": "ok"}')
        self.assertEqual(out["verdict"], "pass")
        self.assertAlmostEqual(out["score"], 0.9)

    def test_markdown_fence_and_prose(self):
        text = 'Here is my assessment:\n```json\n{"verdict": "fail", "score": 0.1, "reason": "loop"}\n```\nHope that helps.'
        out = parse_verdict(text)
        self.assertEqual(out["verdict"], "fail")

    def test_garbage_becomes_unknown(self):
        out = parse_verdict("I cannot decide.")
        self.assertEqual(out["verdict"], "unknown")
        self.assertIn("unparseable", out["reason"])

    def test_invalid_verdict_becomes_unknown(self):
        out = parse_verdict('{"verdict": "maybe", "score": 0.5}')
        self.assertEqual(out["verdict"], "unknown")

    def test_score_clamped(self):
        out = parse_verdict('{"verdict": "pass", "score": 7}')
        self.assertEqual(out["score"], 1.0)


if __name__ == "__main__":
    unittest.main()
