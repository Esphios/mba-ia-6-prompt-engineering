"""Acceptance tests for the cost/latency/quality teaching example."""
import importlib.util
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
import unittest


def load_example():
    path = Path(__file__).with_name("5-cost-latency-quality.py")
    spec = importlib.util.spec_from_file_location("cost_demo", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TeachingTests(unittest.TestCase):
    def setUp(self):
        self.demo = load_example()

    def test_cost_uses_distinct_input_and_output_rates(self):
        self.assertEqual(self.demo.estimate_cost(1000, 200, Decimal("2"), Decimal("10")),
                         Decimal("0.004"))

    def test_invalid_and_missing_rates(self):
        for value in (Decimal("-1"), Decimal("NaN"), Decimal("Infinity")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.demo.estimate_cost(100, 100, value, Decimal("1"))
        self.assertIsNone(self.demo.estimate_cost(None, 100, Decimal("2"), Decimal("10")))

    def test_quality_rubric_is_shared_and_explicit(self):
        self.assertEqual(len(self.demo.QUALITY_CRITERIA), 4)
        self.assertEqual(self.demo.quality_score([True, True, False, True]), 3)
        with self.assertRaises(ValueError):
            self.demo.quality_score([True])
        with self.assertRaises(ValueError):
            self.demo.quality_score([1, 1, 1, 1])

    def test_all_variants_produce_comparable_observations(self):
        calls = []
        reviewed = []
        def invoke(prompt):
            calls.append(prompt)
            index = len(calls)
            response = SimpleNamespace(content=f"response {index}", response_metadata={
                "token_usage": {"prompt_tokens": index * 100,
                                "completion_tokens": 50, "total_tokens": index * 100 + 50}})
            return response, index / 10
        def assess(name, content):
            reviewed.append((name, content))
            return [True, True, len(reviewed) > 1, False]
        rows = self.demo.run_comparison(invoke, rates=(Decimal("2"), Decimal("10")), assess=assess)
        self.assertEqual(len(set(calls)), 3)
        self.assertEqual(len(reviewed), 3)
        self.assertEqual([r["quality"] for r in rows], [2, 3, 3])
        self.assertEqual([r["cost"] for r in rows], [Decimal("0.0007"), Decimal("0.0009"), Decimal("0.0011")])
        self.assertEqual([r["latency"] for r in rows], [0.1, 0.2, 0.3])

    def test_unmeasured_values_stay_unknown(self):
        rows = self.demo.run_comparison(lambda _: (SimpleNamespace(content="x", response_metadata={}), 1))
        self.assertTrue(all(r["cost"] is None and r["quality"] is None for r in rows))
        self.assertTrue(all(r["input_tokens"] is None for r in rows))


if __name__ == "__main__":
    unittest.main()
