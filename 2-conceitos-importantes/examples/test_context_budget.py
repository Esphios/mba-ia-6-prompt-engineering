"""Regression of the actual local budget example; no provider calls."""
import contextlib
import io
from pathlib import Path
import runpy
import unittest

SCRIPT = Path(__file__).with_name('1-context-window-budget.py')


class ContextBudgetTests(unittest.TestCase):
    def test_compaction_preserves_coupon_policy(self):
        with contextlib.redirect_stdout(io.StringIO()):
            namespace = runpy.run_path(str(SCRIPT))
        self.assertTrue(any('somente com aprovacao manual' in part.content
                            for part in namespace['compact_parts']))

    def test_output_reservation_in_overflow(self):
        with contextlib.redirect_stdout(io.StringIO()):
            namespace = runpy.run_path(str(SCRIPT))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            namespace['print_budget']([namespace['ContextPart']('input', 'um dois tres')],
                                      window_limit=5, output_reserve=3)
        self.assertIn('Excesso sobre a janela: 1 tokens', output.getvalue())


if __name__ == '__main__':
    unittest.main(verbosity=2)
