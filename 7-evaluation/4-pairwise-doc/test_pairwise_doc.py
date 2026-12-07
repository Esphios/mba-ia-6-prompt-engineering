import importlib.util
import json
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

DIMS = ('structural_completeness', 'technical_precision', 'clarity_and_utility', 'reference_alignment', 'conciseness_vs_detail')


def load_helper():
    stubs = {
        'langsmith': types.ModuleType('langsmith'),
        'langsmith.evaluation': types.ModuleType('langsmith.evaluation'),
        'langsmith.schemas': types.ModuleType('langsmith.schemas'),
        'shared': types.ModuleType('shared'),
        'shared.clients': types.ModuleType('shared.clients'),
        'shared.parsers': types.ModuleType('shared.parsers'),
    }
    stubs['shared'].__path__ = [str(Path(__file__).resolve().parent.parent / 'shared')]
    stubs['langsmith.evaluation'].comparison_evaluator = lambda fn: fn
    stubs['langsmith.schemas'].Run = types.SimpleNamespace
    stubs['langsmith.schemas'].Example = types.SimpleNamespace
    stubs['shared.clients'].get_model_name = lambda: 'fixture-model'
    stubs['shared.clients'].get_temperature = lambda: 0
    stubs['shared.parsers'].coerce_text_content = str
    stubs['shared.parsers'].parse_json_response = lambda text: json.loads(text)
    spec = importlib.util.spec_from_file_location('doc_pairwise', Path(__file__).with_name('pairwise_helpers.py'))
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, stubs):
        spec.loader.exec_module(module)
    return module, stubs


def judgment(a=8, b=7, decision='A'):
    reasoning = {dim: {'score_a': a, 'score_b': b, 'justification': 'Evidence from source.'} for dim in DIMS}
    reasoning.update(score_total_a=5*a, score_total_b=5*b, final_decision='Evidence supports the scores.')
    return {'decision': decision, 'reasoning': reasoning}


class PairwiseTests(unittest.TestCase):
    def setUp(self):
        self.module, self.stubs = load_helper()
        self.calls = []
        self.runs = [types.SimpleNamespace(id='a', reference_example_id='e', error=None, outputs={'output':'first'}), types.SimpleNamespace(id='b', reference_example_id='e', error=None, outputs={'output':'second'})]
        self.example = types.SimpleNamespace(id='e', inputs={'files':'code'}, outputs={'reference':'reference'})

    def evaluate(self, value, raw=False):
        def create(**kwargs):
            self.calls.append(kwargs)
            return types.SimpleNamespace(choices=[types.SimpleNamespace(finish_reason='stop', message=types.SimpleNamespace(content=value if raw else json.dumps(value)))])
        client = types.SimpleNamespace(chat=types.SimpleNamespace(completions=types.SimpleNamespace(create=create)))
        with patch.dict(sys.modules, self.stubs):
            judge = self.module.create_pairwise_judge('{code}\n{answer_a}\n{answer_b}\n{reference}', client)
            return judge(self.runs, self.example)

    def test_a_wins(self):
        self.assertEqual(self.evaluate(judgment())['scores'], {'a':1.0,'b':0.0})

    def test_b_wins(self):
        self.assertEqual(self.evaluate(judgment(7,8,'B'))['scores'], {'a':0.0,'b':1.0})

    def test_tie(self):
        self.assertEqual(self.evaluate(judgment(7,7,'TIE'))['scores'], {'a':0.5,'b':0.5})

    def test_invalid_json_not_tie(self):
        with self.assertRaises(ValueError): self.evaluate('garbage', raw=True)

    def test_unknown_decision(self):
        with self.assertRaises(ValueError): self.evaluate(judgment(decision='UNKNOWN'))

    def test_wrong_winner(self):
        with self.assertRaises(ValueError): self.evaluate(judgment(decision='B'))

    def test_score_sum_mismatch(self):
        j=judgment(); j['reasoning']['score_total_a']=39
        with self.assertRaises(ValueError): self.evaluate(j)

    def test_dimension_missing(self):
        j=judgment(); del j['reasoning'][DIMS[0]]
        with self.assertRaises(ValueError): self.evaluate(j)

    def test_invalid_score(self):
        for score in (True, '8', 11, -1, float('nan')):
            with self.subTest(score=score):
                j=judgment(); j['reasoning'][DIMS[0]]['score_a']=score
                with self.assertRaises(ValueError): self.evaluate(j)

    def test_blank_justification(self):
        j=judgment(); j['reasoning'][DIMS[0]]['justification']=' '
        with self.assertRaises(ValueError): self.evaluate(j)

    def test_failed_run(self):
        self.runs[0].error='failure'
        with self.assertRaises(ValueError): self.evaluate(judgment())
        self.assertEqual(self.calls, [])

    def test_missing_output(self):
        self.runs[0].outputs={}
        with self.assertRaises(ValueError): self.evaluate(judgment())
        self.assertEqual(self.calls, [])

    def test_duplicate_run_id(self):
        self.runs[1].id='a'
        with self.assertRaises(ValueError): self.evaluate(judgment())
        self.assertEqual(self.calls, [])

    def test_mismatched_example(self):
        self.runs[1].reference_example_id='other'
        with self.assertRaises(ValueError): self.evaluate(judgment())
        self.assertEqual(self.calls, [])

    def test_missing_reference(self):
        self.example.outputs={}
        with self.assertRaises(ValueError): self.evaluate(judgment())
        self.assertEqual(self.calls, [])

    def test_source_file_map(self):
        self.example.inputs={'files': {'b.py':'b()', 'a.py':'a()'}}
        self.assertEqual(self.evaluate(judgment())['scores'], {'a':1.0,'b':0.0})
        self.assertIn('{"a.py": "a()", "b.py": "b()"}', self.calls[0]['messages'][0]['content'])

    def test_empty_source_map(self):
        self.example.inputs={'files': {}}
        with self.assertRaises(ValueError): self.evaluate(judgment())
        self.assertEqual(self.calls, [])

    def test_duplicate_json_key(self):
        raw=json.dumps(judgment()).replace('"decision": "A"', '"decision": "B", "decision": "A"')
        with self.assertRaises(ValueError): self.evaluate(raw, raw=True)

    def test_fractional_score(self):
        j=judgment(); j['reasoning'][DIMS[0]]['score_a']=8.5; j['reasoning']['score_total_a']=40.5
        with self.assertRaises(ValueError): self.evaluate(j)


if __name__ == '__main__':
    unittest.main()
