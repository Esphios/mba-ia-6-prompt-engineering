import contextlib
import io
import json
import os
from pathlib import Path
import runpy
import sys
import types
import unittest
from unittest.mock import patch

ROOT = Path(os.environ.get('ENRICHMENT_ROOT', Path(__file__).parent))

class Chain:
    def __init__(self, *args, **kwargs):
        self.calls = 0
        self.answer = None
    def __or__(self, other):
        return self
    @classmethod
    def from_messages(cls, *args):
        return cls()
    def invoke(self, data):
        self.calls += 1
        return self.answer(data) if callable(self.answer) else self.answer


def load(name):
    mods = {n: types.ModuleType(n) for n in ('dotenv', 'langchain', 'langchain.chat_models', 'langchain_core', 'langchain_core.prompts', 'langchain_core.output_parsers')}
    mods['dotenv'].load_dotenv = lambda: None
    mods['langchain.chat_models'].init_chat_model = Chain
    for n in ('PromptTemplate', 'ChatPromptTemplate'):
        setattr(mods['langchain_core.prompts'], n, Chain)
    for n in ('JsonOutputParser', 'StrOutputParser'):
        setattr(mods['langchain_core.output_parsers'], n, Chain)
    with patch.dict(sys.modules, mods):
        return runpy.run_path(str(ROOT / name))


class RefinementTests(unittest.TestCase):
    def setUp(self):
        self.m = load('1-ITER_RETGEN.py')
        self.fn = self.m['iter_retgen_multi']
        self.g = self.fn.__globals__
        for n in ('draft_chain', 'query_chain', 'fill_chain', 'expansion_chain'):
            self.g[n] = Chain()
        self.g['draft_chain'].answer = '[MISSING: langchain agents]'
        self.g['query_chain'].answer = '{"langchain agents": "langchain agents"}'
        self.g['fill_chain'].answer = lambda d: d['draft'] + ' [MISSING: b]'
        self.g['expansion_chain'].answer = 'No markers'

    def test_invalid_rewrites_stop_after_three_rounds(self):
        with contextlib.redirect_stdout(io.StringIO()):
            answer = self.fn('question', max_iters=8)
        self.assertEqual(self.g['fill_chain'].calls, 3)
        self.assertEqual(answer, '[MISSING: langchain agents]')

    def test_zero_markers_not_verified(self):
        self.g['draft_chain'].answer = 'False factual claim'
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.fn('question')
        self.assertIn('unverified', out.getvalue().lower())
        self.assertNotIn('comprehensive and complete', out.getvalue().lower())

    def test_bad_iteration_limit_no_model_call(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
            self.fn('question', max_iters=True)
        self.assertEqual(self.g['draft_chain'].calls, 0)


class EnrichmentTests(unittest.TestCase):
    def setUp(self):
        self.m = load('2-query-enrichment.py')
        self.obj = object.__new__(self.m['QueryEnricher'])
        self.obj.enrichment_chain = Chain()
        self.valid = {'is_complex': False, 'sub_queries': [], 'clarifications': [], 'entities': []}

    def supply(self, value):
        # Simulate only the LangChain output boundary: baseline parser returns
        # a dict, candidate StrOutputParser returns the original text.
        raw = value if isinstance(value, str) else json.dumps(value)
        self.obj.enrichment_chain.answer = (lambda _: json.loads(raw)) if 'JsonOutputParser' in self.m else raw

    def test_valid_structure(self):
        self.supply(self.valid)
        self.assertEqual(self.obj.enrich('q'), self.valid)

    def test_wrong_boolean(self):
        self.supply(dict(self.valid, is_complex='false'))
        with self.assertRaises(ValueError):
            self.obj.enrich('q')

    def test_missing_field(self):
        self.supply({k:v for k,v in self.valid.items() if k != 'entities'})
        with self.assertRaises(ValueError):
            self.obj.enrich('q')

    def test_extra_field(self):
        self.supply(dict(self.valid, unexpected=True))
        with self.assertRaises(ValueError):
            self.obj.enrich('q')

    def test_duplicate_key(self):
        self.supply(json.dumps(self.valid)[:-1] + ', "entities": []}')
        with self.assertRaises(ValueError):
            self.obj.enrich('q')

    def test_parser_error_is_not_clarification(self):
        self.supply('invalid json')
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError):
            self.obj.enrich('q')

    def session(self, inputs):
        config = self.m['EnrichmentConfig'](max_rounds=1, required_information=[{'field':'repo','question':'Repository?'}])
        e = types.SimpleNamespace(config=config, enrich=lambda _: dict(self.valid), generate_natural_question=lambda q, c: q)
        with patch('builtins.input', side_effect=inputs), contextlib.redirect_stdout(io.StringIO()):
            return self.m['EnrichmentSession'](e).run('review my PR')[1]

    def test_empty_model_clarifications_not_completion(self):
        result = self.session(['', 'no'])
        self.assertEqual(result.get('status'), 'partial')
        self.assertEqual(result.get('missing_fields'), ['repo'])

    def test_explicit_confirmation_completes_custom_requirement(self):
        result = self.session(['my-repo'])
        self.assertEqual(result.get('status'), 'complete')
        self.assertEqual(result.get('confirmed_fields'), {'repo':'my-repo'})

    def test_model_clarification_is_used_for_configured_field(self):
        config = self.m['EnrichmentConfig'](max_rounds=1, required_information=[
            {'field': 'repo', 'question': 'Repository?'},
            {'field': 'branch', 'question': 'Branch?'},
        ])
        enriched = dict(self.valid, clarifications=[
            '[repo] Which repository contains the PR?',
            '[unconfigured] What is your secret?',
        ])
        e = types.SimpleNamespace(config=config, enrich=lambda _: enriched,
                                  generate_natural_question=lambda q, c: q)
        with patch('builtins.input', side_effect=['my-repo', 'main']) as ask, contextlib.redirect_stdout(io.StringIO()):
            _, result = self.m['EnrichmentSession'](e).run('review my PR')
        self.assertIn('Which repository contains the PR?', ask.call_args_list[0].args[0])
        self.assertIn('Branch?', ask.call_args_list[1].args[0])
        self.assertEqual(result['confirmed_fields'], {'repo': 'my-repo', 'branch': 'main'})
        self.assertEqual(ask.call_count, 2)

    def test_duplicate_config_field_rejected(self):
        with self.assertRaises(ValueError):
            self.m['EnrichmentConfig'](required_information=[{'field':'repo','question':'A?'},{'field':'repo','question':'B?'}])

if __name__ == '__main__':
    unittest.main()
