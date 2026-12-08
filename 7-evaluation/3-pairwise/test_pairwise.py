"""Offline contract tests; SDK decorator and transport are stubbed."""
import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

N = types.SimpleNamespace


class PairwiseTests(unittest.TestCase):
    def setUp(self):
        stubs = {name: types.ModuleType(name) for name in (
            'langsmith', 'langsmith.evaluation', 'langsmith.schemas',
            'shared', 'shared.clients', 'shared.parsers')}
        stubs['langsmith.evaluation'].comparison_evaluator = lambda fn: fn
        stubs['langsmith.schemas'].Run = N
        stubs['langsmith.schemas'].Example = N
        stubs['shared.clients'].get_model_name = lambda: 'fixture'
        stubs['shared.clients'].get_temperature = lambda: 0
        stubs['shared.parsers'].coerce_text_content = str
        self.stubs = stubs
        spec = importlib.util.spec_from_file_location('pairwise', Path(__file__).with_name('pairwise_helpers.py'))
        self.module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, stubs):
            spec.loader.exec_module(self.module)
        self.runs = [N(id='a', reference_example_id='e', error=None, outputs={'output':'first'}),
                     N(id='b', reference_example_id='e', error=None, outputs={'output':'second'})]
        self.example = N(id='e', inputs={'code':'source'})
        self.calls = []

    def evaluate(self, content='A', finish='stop', count=1):
        def create(**kwargs):
            self.calls.append(kwargs)
            return N(choices=[N(finish_reason=finish, message=N(content=content))] * count)
        client = N(chat=N(completions=N(create=create)))
        with patch.dict(sys.modules, self.stubs):
            judge = self.module.create_pairwise_evaluator('{code}\n{answer_a}\n{answer_b}', client)
            return judge(self.runs, self.example)

    def rejected_input(self):
        with self.assertRaises(ValueError):
            self.evaluate()
        self.assertEqual(self.calls, [])

    def test_a(self):
        self.assertEqual(self.evaluate()['scores'], {'a':1.0,'b':0.0})

    def test_b(self):
        self.assertEqual(self.evaluate('B')['scores'], {'a':0.0,'b':1.0})

    def test_tie(self):
        self.assertEqual(self.evaluate('TIE')['scores'], {'a':0.5,'b':0.5})

    def test_invalid_decision(self):
        with self.assertRaises(ValueError): self.evaluate('unknown')

    def test_failed_run(self):
        self.runs[0].error = 'failed'
        self.rejected_input()

    def test_duplicate_id(self):
        self.runs[1].id = 'a'
        self.rejected_input()

    def test_mismatched_example(self):
        self.runs[1].reference_example_id = 'wrong'
        self.rejected_input()

    def test_missing_example(self):
        self.example = None
        self.rejected_input()

    def test_empty_code(self):
        self.example.inputs['code'] = ' '
        self.rejected_input()

    def test_missing_answer(self):
        self.runs[0].outputs = {}
        self.rejected_input()

    def test_truncated_decision(self):
        with self.assertRaises(ValueError): self.evaluate(finish='length')

    def test_multiple_choices(self):
        with self.assertRaises(ValueError): self.evaluate(count=2)


if __name__ == '__main__':
    unittest.main()
