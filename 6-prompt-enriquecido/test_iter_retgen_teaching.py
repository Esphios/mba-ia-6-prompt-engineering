"""Acceptance tests for the teaching contract, independent of paid model calls."""
import contextlib
import io
import json
import unittest

from test_enrichment_guards import Chain, load


class IterRetGenTeachingTests(unittest.TestCase):
    def setUp(self):
        self.fn = load("1-ITER_RETGEN.py")["iter_retgen_multi"]
        self.g = self.fn.__globals__
        for name in ("draft_chain", "query_chain", "fill_chain", "expansion_chain"):
            self.g[name] = Chain()
        self.g["draft_chain"].answer = (
            "[MISSING: langchain agents]\n[MISSING: langgraph durable execution]"
        )
        self.g["query_chain"].answer = lambda d: json.dumps({
            gap: gap for gap in self.g["missing_gaps"](d["draft"])
        })
        self.g["expansion_chain"].answer = lambda d: d["draft"]

    def run_example(self, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()) as trace:
            answer = self.fn("Explain LangChain and LangGraph", **kwargs)
        return answer, trace.getvalue()

    def test_two_rounds_use_retrieved_passages(self):
        def fill(data):
            evidence = json.loads(data["evidence"])
            gap = next(iter(evidence))
            return json.dumps({gap: evidence[gap][0]["id"]})
        self.g["fill_chain"].answer = fill
        answer, trace = self.run_example()
        self.assertEqual(self.g["fill_chain"].calls, 2)
        self.assertNotIn("[MISSING:", answer)
        self.assertIn("https://", answer)
        self.assertIn("ITERATION 1", trace)
        self.assertIn("ITERATION 2", trace)

    def test_no_retrieval_preserves_unknown_gap(self):
        self.g["draft_chain"].answer = "[MISSING: unknown benchmark xyz]"
        self.g["fill_chain"].answer = '{"unknown benchmark xyz": "langgraph"}'
        answer, _ = self.run_example(max_iters=3)
        self.assertEqual(answer, "[MISSING: unknown benchmark xyz]")
        self.assertEqual(self.g["fill_chain"].calls, 0)

    def test_forged_source_id_cannot_remove_marker(self):
        self.g["fill_chain"].answer = '{"langchain agents": "invented-id"}'
        answer, _ = self.run_example(max_iters=3)
        self.assertIn("[MISSING: langchain agents]", answer)
        self.assertIn("[MISSING: langgraph durable execution]", answer)
        self.assertEqual(self.g["fill_chain"].calls, 3)

    def test_iteration_cap_is_observable(self):
        self.g["fill_chain"].answer = lambda d: json.dumps({
            gap: items[0]["id"] for gap, items in json.loads(d["evidence"]).items()
        })
        answer, _ = self.run_example(max_iters=1)
        self.assertEqual(answer.count("[MISSING:"), 1)


if __name__ == "__main__":
    unittest.main()
