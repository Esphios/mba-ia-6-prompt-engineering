"""Offline regression of the teaching gate, not a factual report audit."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


def load_module():
    source = Path(__file__).with_name("4-bounded-report-review.py")
    spec = importlib.util.spec_from_file_location("bounded_review", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


review = load_module()
COMPLETE = "\n\n".join(f"{marker}\n\nConteúdo" for marker in review.CRITERIA.values())


class ReviewTests(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(review.evaluate(COMPLETE), [])

    def test_initial_report_has_missing_sections(self):
        self.assertEqual(len(review.evaluate(review.INITIAL_REPORT)), 5)

    def test_inline_marker_is_not_section(self):
        text = COMPLETE.replace("## Objetivo\n", "Menção: ## Objetivo\n")
        self.assertIn("Objetivo", review.evaluate(text))

    def test_prefix_is_not_exact_heading(self):
        text = COMPLETE.replace("## Objetivo\n", "## Objetivos futuros\n")
        self.assertIn("Objetivo", review.evaluate(text))

    def test_empty_body_is_not_complete(self):
        text = COMPLETE.replace("## Objetivo\n\nConteúdo", "## Objetivo")
        self.assertIn("Objetivo", review.evaluate(text))

    def test_duplicate_is_ambiguous(self):
        self.assertIn("Objetivo", review.evaluate(COMPLETE + "\n## Objetivo\nOutro"))

    def test_fenced_marker_is_not_section(self):
        text = COMPLETE.replace("## Objetivo\n\nConteúdo", "```md\n## Objetivo\nConteúdo\n```")
        self.assertIn("Objetivo", review.evaluate(text))

    def test_unresolved_loop_fails_without_llm(self):
        incomplete = COMPLETE.replace("## Objetivo\n\nConteúdo", "")
        with tempfile.TemporaryDirectory() as tmp, patch.object(review, "GENERATED_DIR", Path(tmp)), patch.object(review, "INITIAL_REPORT", incomplete), patch.object(review, "invoke_llm_reviewer") as llm:
            with self.assertRaises(SystemExit) as error:
                review.main()
            self.assertNotEqual(error.exception.code, 0)
            llm.assert_not_called()
            self.assertTrue((Path(tmp) / "review-loop/final-component-report.md").exists())


if __name__ == "__main__":
    unittest.main()
