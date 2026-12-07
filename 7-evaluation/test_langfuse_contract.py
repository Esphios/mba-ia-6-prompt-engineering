"""Offline regression of the real Langfuse helpers and scoring entrypoints."""
import ast
import importlib.util
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace as NS
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / '5-langfuse'))
import langfuse_helpers as helper

DIMS = ('structural_completeness', 'technical_precision', 'clarity_and_utility',
        'reference_alignment', 'conciseness_vs_detail')


def judgment(a=8, b=7, decision='A'):
    reasoning = {dim: {'score_a': a, 'score_b': b, 'justification': 'Source evidence'} for dim in DIMS}
    reasoning.update(score_total_a=a*5, score_total_b=b*5, final_decision='Explanation')
    return {'decision': decision, 'reasoning': reasoning}


def load_correctness():
    path = ROOT / '5-langfuse' / '1-correctness-langfuse.py'
    # Compare the actual pure legacy function without importing SDK or credentials.
    tree = ast.parse(path.read_text(encoding='utf-8'))
    if any(isinstance(node, ast.FunctionDef) and node.name == 'compare_findings' for node in tree.body):
        node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'compare_findings')
        if not any(isinstance(n, ast.FunctionDef) and n.name == 'evaluate_item' for n in tree.body):
            ns = {}
            exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), 'exec'), ns)
            return NS(**ns)
    spec = importlib.util.spec_from_file_location('correctness', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_pairwise():
    path = ROOT / '5-langfuse' / 'run.py'
    spec = importlib.util.spec_from_file_location('fuse_pairwise', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def finding(kind='ignored_error', severity='high'):
    return {'type': kind, 'severity': severity}


def response(content, finish='stop'):
    return NS(content=content, response_metadata={'finish_reason': finish})


class RubricTests(unittest.TestCase):
    def parse(self, obj):
        return helper.parse_judge_response(json.dumps(obj))[0]

    def test_valid_a(self): self.assertEqual(self.parse(judgment()), 'A')
    def test_valid_b(self): self.assertEqual(self.parse(judgment(7, 8, 'B')), 'B')
    def test_tie(self): self.assertEqual(self.parse(judgment(7, 7, 'TIE')), 'TIE')
    def test_invalid_json(self):
        with self.assertRaises(ValueError): helper.parse_judge_response('garbage')
    def test_duplicate_key(self):
        raw = json.dumps(judgment()).replace('"decision": "A"', '"decision": "B", "decision": "A"')
        with self.assertRaises(ValueError): helper.parse_judge_response(raw)
    def test_missing_dimension(self):
        obj = judgment(); del obj['reasoning'][DIMS[0]]
        with self.assertRaises(ValueError): self.parse(obj)
    def test_wrong_total(self):
        obj = judgment(); obj['reasoning']['score_total_a'] = 39
        with self.assertRaises(ValueError): self.parse(obj)
    def test_wrong_winner(self):
        with self.assertRaises(ValueError): self.parse(judgment(decision='B'))
    def test_wrong_type_score(self):
        for value in (True, 8.5, '8', -1, 11, float('nan')):
            with self.subTest(value=value):
                obj = judgment(); obj['reasoning'][DIMS[0]]['score_a'] = value
                with self.assertRaises(ValueError): self.parse(obj)
    def test_blank_justification(self):
        obj = judgment(); obj['reasoning'][DIMS[0]]['justification'] = ' '
        with self.assertRaises(ValueError): self.parse(obj)
    def test_extra_prose(self):
        with self.assertRaises(ValueError): helper.parse_judge_response('```json\n' + json.dumps(judgment()) + '\n``` extra')


class FindingsTests(unittest.TestCase):
    def setUp(self): self.module = load_correctness()
    def test_false_positive(self):
        scores = self.module.compare_findings([finding(), finding('invented')], [finding()])
        self.assertEqual(scores, {'precision': .5, 'recall': 1., 'f1': 2/3, 'exact_set_match': 0.})
    def test_empty_both(self):
        self.assertEqual(self.module.compare_findings([], []), {'precision': 0., 'recall': 0., 'f1': 0., 'exact_set_match': 1.})
    def test_missing_findings(self):
        with self.assertRaises(ValueError): self.module.compare_findings(None, [])
    def test_invalid_finding(self):
        for row in ({}, {'type': 'a', 'severity': 'wrong'}, {'type': '', 'severity': 'high'}):
            with self.subTest(row=row), self.assertRaises(ValueError): self.module.compare_findings([row], [])
    def test_duplicate_set(self):
        self.assertEqual(self.module.compare_findings([finding(), finding()], [finding()]), {'precision': 1., 'recall': 1., 'f1': 1., 'exact_set_match': 1.})


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.client = Mock()
        self.handler = lambda: NS(last_trace_id='trace')
    def correct(self, raw, expected=None, finish='stop', handler=None):
        module = load_correctness()
        item = NS(input={'code':'code'}, expected_output={'findings':[finding()]} if expected is None else expected)
        chain = Mock(); chain.invoke.return_value = response(raw, finish)
        module.evaluate_item(item, chain, handler or self.handler, self.client, 'case')
        return chain
    def test_correctness_valid(self):
        self.correct(json.dumps({'findings':[finding()]}))
        calls = [c.kwargs for c in self.client.create_score.call_args_list]
        self.assertEqual(len(calls), 4)
        self.assertEqual({c['name']: c['value'] for c in calls}, {'findings_precision':1., 'findings_recall':1., 'findings_f1':1., 'findings_exact_set_match':1.})
    def test_correctness_invalid_no_score(self):
        for raw in ('garbage', '{}', '{"findings":[],"findings":[]}', '{"findings":null}'):
            with self.subTest(raw=raw), self.assertRaises(ValueError): self.correct(raw)
        self.client.create_score.assert_not_called()
    def test_correctness_truncated(self):
        with self.assertRaises(ValueError): self.correct('{"findings":[]}', finish='length')
        self.client.create_score.assert_not_called()
    def test_correctness_missing_trace(self):
        with self.assertRaises(ValueError): self.correct('{"findings":[]}', handler=lambda: NS(last_trace_id=None))
        self.client.create_score.assert_not_called()
    def test_correctness_bad_reference(self):
        with self.assertRaises(ValueError): self.correct('{"findings":[]}', expected={})
        self.client.create_score.assert_not_called()
    def pairwise(self, raw=None, ids=('a','b','j'), expected=None, finish='stop'):
        module = load_pairwise()
        chains = [Mock(), Mock(), Mock()]
        for chain, ans in zip(chains, ['first','second',json.dumps(judgment()) if raw is None else raw], strict=True):
            chain.invoke.return_value = response(ans, finish)
        factory = iter(NS(last_trace_id=id_) for id_ in ids).__next__
        item = NS(input={'files':{'b.py':'b()', 'a.py':'a()'}}, expected_output={'reference':'ref'} if expected is None else expected)
        module.evaluate_item(item, *chains, factory, self.client, 'case')
        return chains
    def test_pairwise_valid(self):
        chains = self.pairwise()
        calls = [c.kwargs for c in self.client.create_score.call_args_list]
        self.assertEqual([(c['trace_id'], c['value']) for c in calls], [('j','A'), ('a','Won'), ('b','Lost')])
        self.assertEqual(chains[2].invoke.call_args.args[0]['code'], '{"a.py": "a()", "b.py": "b()"}')
    def test_pairwise_invalid_no_score(self):
        with self.assertRaises(ValueError): self.pairwise('garbage')
        self.client.create_score.assert_not_called()
    def test_pairwise_duplicate_trace(self):
        with self.assertRaises(ValueError): self.pairwise(ids=('a','a','j'))
        self.client.create_score.assert_not_called()
    def test_pairwise_missing_trace(self):
        with self.assertRaises(ValueError): self.pairwise(ids=('a','b',None))
        self.client.create_score.assert_not_called()
    def test_pairwise_missing_reference(self):
        with self.assertRaises(ValueError): self.pairwise(expected={})
        self.client.create_score.assert_not_called()
    def test_pairwise_truncated(self):
        with self.assertRaises(ValueError): self.pairwise(finish='length')
        self.client.create_score.assert_not_called()

class TemplateTests(unittest.TestCase):
    def build(self, rendered, expected):
        from string import Formatter
        module = load_pairwise()
        prompt = NS(prompt=[{'role':'user','content':'{{files}}'}], get_langchain_prompt=Mock(return_value=rendered))
        def from_messages(messages):
            variables = sorted({field for _, text in messages for _, field, _, _ in Formatter().parse(text) if field is not None})
            return NS(input_variables=variables, messages=messages, __or__=lambda x: x)
        class Template:
            @staticmethod
            def from_messages(messages):
                instance = from_messages(messages)
                class ChainTemplate:
                    input_variables = instance.input_variables
                    def __or__(self, llm): return instance.messages
                return ChainTemplate()
        sdk = ModuleType('langchain_core.prompts'); sdk.ChatPromptTemplate = Template
        with patch.dict(sys.modules, {'langchain_core.prompts':sdk}):
            result = module.langfuse_prompt_to_chain(prompt, object(), expected)
        prompt.get_langchain_prompt.assert_called_once_with()
        return result

    def test_langfuse_conversion(self):
        messages = self.build([('user','Here are files: {files}')], {'files'})
        self.assertIn('ACTUAL_CODE', messages[0][1].format(files='ACTUAL_CODE'))
    def test_missing_template_variable(self):
        with self.assertRaises(ValueError): self.build([('user','Here are files: {{files}}')], {'files'})
    def test_text_prompt_conversion(self):
        messages = self.build('Code: {code} JSON: {{"x": 1}}', {'code'})
        self.assertEqual(messages[0][1].format(code='source'), 'Code: source JSON: {"x": 1}')


if __name__ == '__main__': unittest.main()
