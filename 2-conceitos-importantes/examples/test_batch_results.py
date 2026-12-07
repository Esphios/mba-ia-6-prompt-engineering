"""Exercise the actual teaching script with its model boundary mocked."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).with_name('3-cache-and-batch-patterns.py')


def row(identifier, severity='INFO', decision=False):
    return {'id': identifier, 'severity': severity, 'should_open_issue': decision}


VALID = [row('log-1'), row('log-2', 'ERROR', True),
         row('log-3', 'WARN'), row('log-4', 'ERROR', True)]


def run_example(rows, *, raw=None):
    content = raw if raw is not None else '\n'.join(map(json.dumps, rows))
    utils = ModuleType('utils')
    utils.estimate_tokens = lambda text: len(text.split())
    utils.invoke_messages = lambda messages: SimpleNamespace(content=content)
    utils.print_prompt = lambda *args: None
    utils.print_response = lambda response: None
    output = io.StringIO()
    with patch.dict(sys.modules, {'utils': utils}), contextlib.redirect_stdout(output):
        try:
            runpy.run_path(str(SCRIPT), run_name='__main__')
        except SystemExit as exc:
            return exc.code, output.getvalue()
    return 0, output.getvalue()


class BatchResultsTests(unittest.TestCase):
    def test_valid_reordered(self):
        code, output = run_example(list(reversed(VALID)))
        self.assertEqual(code, 0)
        self.assertIn('4 resultados validados', output)

    def test_missing(self):
        self.assertNotEqual(run_example(VALID[:-1])[0], 0)

    def test_duplicate(self):
        self.assertNotEqual(run_example(VALID + [VALID[0]])[0], 0)

    def test_unknown(self):
        self.assertNotEqual(run_example(VALID + [row('unknown')])[0], 0)

    def test_non_boolean(self):
        self.assertNotEqual(run_example([dict(VALID[0], should_open_issue='false')] + VALID[1:])[0], 0)

    def test_unknown_severity(self):
        self.assertNotEqual(run_example([dict(VALID[0], severity='banana')] + VALID[1:])[0], 0)

    def test_malformed_json(self):
        self.assertNotEqual(run_example([], raw='not JSON')[0], 0)

    def test_extra_field(self):
        self.assertNotEqual(run_example([dict(VALID[0], extra='untrusted')] + VALID[1:])[0], 0)

    def test_non_object(self):
        self.assertNotEqual(run_example([None] + VALID[1:])[0], 0)


    def test_duplicate_id_key(self):
        raw = '{"id":"unknown","id":"log-1","severity":"INFO","should_open_issue":false}'
        self.assertNotEqual(run_example([], raw=raw + '\n' + '\n'.join(map(json.dumps, VALID[1:])))[0], 0)

    def test_duplicate_severity_key(self):
        raw = '{"id":"log-1","severity":"ERROR","severity":"INFO","should_open_issue":false}'
        self.assertNotEqual(run_example([], raw=raw + '\n' + '\n'.join(map(json.dumps, VALID[1:])))[0], 0)

    def test_duplicate_decision_key(self):
        raw = '{"id":"log-1","severity":"INFO","should_open_issue":true,"should_open_issue":false}'
        self.assertNotEqual(run_example([], raw=raw + '\n' + '\n'.join(map(json.dumps, VALID[1:])))[0], 0)

    def test_bytes_content(self):
        self.assertNotEqual(run_example([], raw='\n'.join(map(json.dumps, VALID)).encode())[0], 0)

    def test_list_content(self):
        self.assertNotEqual(run_example([], raw=VALID)[0], 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
