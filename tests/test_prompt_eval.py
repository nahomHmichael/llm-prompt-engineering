import unittest

from prompt_eval import evaluate, generate, validate


class EvaluationTests(unittest.TestCase):
    def test_invalid_score(self):
        for value in (True, 11, -1, "4"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate("relevance", {"score": value})

    def test_retry_is_bounded(self):
        responses = iter(["no json", '{"score": 7}'])
        result, failures = generate(
            lambda prompt: next(responses), "relevance", "example", 2
        )
        self.assertEqual((result, failures), ({"score": 7}, 1))
        with self.assertRaises(ValueError):
            generate(lambda prompt: "bad", "relevance", "example", 2)

    def test_demo_reports_both_tasks(self):
        report = evaluate()
        self.assertEqual(report["mode"], "replay")
        self.assertEqual(report["extraction"]["tp"], 2)
        self.assertEqual(report["extraction"]["fp"], 1)
        self.assertEqual(report["extraction"]["fn"], 1)
        self.assertEqual(report["relevance"]["mae"], 1)

    def test_duplicate_json_key_is_invalid(self):
        with self.assertRaises(ValueError):
            generate(
                lambda prompt: '{"score": 1, "score": 2}', "relevance", "example", 1
            )

    def test_spearman_handles_ties_and_constant_values(self):
        from prompt_eval import spearman

        self.assertAlmostEqual(spearman([1, 1, 3], [1, 2, 3]), 0.8660254037844386)
        self.assertIsNone(spearman([3, 3], [1, 2]))
