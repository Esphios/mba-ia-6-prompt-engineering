"""Run the real example with a mocked LLM boundary; never execute generated tests."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).with_name('3-prompt-structure-template.py')
GOOD = {'status': 'ok', 'test_file': 'test("boundary", () => {});',
        'coverage_notes': 'candidate', 'assumptions': []}


def run_example(content):
    utils = ModuleType('utils')
    utils.invoke_or_exit = lambda prompt: (SimpleNamespace(content=content), 0.01)
    utils.print_llm_result = lambda *args, **kwargs: print('CANDIDATE')
    output = io.StringIO()
    with patch.dict(sys.modules, {'utils': utils}), contextlib.redirect_stdout(output):
        try:
            runpy.run_path(str(SCRIPT), run_name='__main__')
        except SystemExit as exc:
            return exc.code, output.getvalue()
    return 0, output.getvalue()


class StructuredResultTests(unittest.TestCase):
    def reject(self, value):
        code, output = run_example(value)
        self.assertNotEqual(code, 0)
        self.assertNotIn('CANDIDATE', output)

    def test_valid_candidate(self):
        code, output = run_example(json.dumps(GOOD))
        self.assertEqual(code, 0)
        self.assertIn('CANDIDATE', output)

    def test_declared_error(self):
        code, output = run_example(json.dumps({'status': 'error', 'reason': 'missing contract'}))
        self.assertNotEqual(code, 0)
        self.assertNotIn('CANDIDATE', output)
        self.assertIn('missing contract', output)

    def test_reject_invalid(self):
        cases = {
            'malformed': 'not JSON',
            'markdown': '```json\n' + json.dumps(GOOD) + '\n```',
            'array_root': '[]',
            'non_text': [GOOD],
            'trailing': json.dumps(GOOD) + ' {}',
            'duplicate': '{"status":"error","status":"ok","test_file":"x","coverage_notes":"x","assumptions":[]}',
            'missing_status': json.dumps({k: v for k, v in GOOD.items() if k != 'status'}),
            'extra_field': json.dumps(dict(GOOD, approved=True)),
            'blank_code': json.dumps(dict(GOOD, test_file=' ')),
            'wrong_notes_type': json.dumps(dict(GOOD, coverage_notes=[])),
            'wrong_assumptions_type': json.dumps(dict(GOOD, assumptions='none')),
            'wrong_assumptions_element': json.dumps(dict(GOOD, assumptions=[True])),
            'ambiguous_error': json.dumps(dict(GOOD, status='error', reason='blocked')),
            'blank_error': json.dumps({'status': 'error', 'reason': ' '}),
        }
        for label, content in cases.items():
            with self.subTest(label=label):
                self.reject(content)


if __name__ == '__main__':
    unittest.main(verbosity=2)
