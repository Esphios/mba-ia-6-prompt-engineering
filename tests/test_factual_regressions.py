"""Offline tests of actual course helpers; SDK boundaries are stand-ins, not integration tests."""
import importlib.util
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import patch
import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def helpers():
    eval_mod = ModuleType('langsmith.evaluation')
    eval_mod.comparison_evaluator = lambda fn: fn
    types = ModuleType('langsmith.evaluation.evaluator')
    types.EvaluationResult = lambda **kwargs: kwargs
    types.EvaluationResults = lambda **kwargs: kwargs
    schemas = ModuleType('langsmith.schemas')
    schemas.Example = schemas.Run = SimpleNamespace
    clients = ModuleType('shared.clients')
    clients.get_model_name = lambda: 'offline-test'
    clients.get_temperature = lambda: 0
    with patch.dict(sys.modules, {'langsmith': ModuleType('langsmith'),
        'langsmith.evaluation': eval_mod, 'langsmith.evaluation.evaluator': types,
        'langsmith.schemas': schemas, 'shared.clients': clients}):
        yield (load('metrics_test', '7-evaluation/2-precision/metrics.py'),
               load('pairwise_test', '7-evaluation/3-pairwise/pairwise_helpers.py'))


def scores(metrics, runs, examples):
    return {x['key']: x['score'] for x in metrics.calculate_precision_recall_f1(
        runs, examples, lambda out: set(out), lambda ex: set(ex))['results']}


def test_micro_aggregation(helpers):
    assert scores(helpers[0], [{'a', 'b'}, {'a'}], [{'a', 'c'}, {'a'}]) == pytest.approx(
        {'precision': 2/3, 'recall': 2/3, 'f1': 2/3})


def test_missing_prediction_is_not_silently_ignored(helpers):
    with pytest.raises(ValueError):
        scores(helpers[0], [{'a'}], [{'a'}, {'b'}])


def test_empty_dataset_rejected(helpers):
    with pytest.raises(ValueError):
        scores(helpers[0], [], [])


def test_run_object_and_invalid_output(helpers):
    m = helpers[0]
    assert m.extract_findings_comparable(SimpleNamespace(outputs={'output':'{"findings":[{"type":"bug","severity":"HIGH"}]}'}, error=None)) == {('bug','high')}
    for bad in ('not JSON', '{}', '{"findings": [null]}', '{"findings": [{"type":"bug"}]}'):
        with pytest.raises(ValueError):
            m.extract_findings_comparable({'output':bad})


def test_valid_empty_findings(helpers):
    assert helpers[0].extract_findings_comparable({'output':'{"findings": []}'}) == set()


def test_reference_mismatch(helpers):
    m = helpers[0]
    with pytest.raises(ValueError):
        m.calculate_precision_recall_f1([SimpleNamespace(reference_example_id='wrong')],
            [SimpleNamespace(id='right')], lambda x: set(), lambda x: set())


def judge(pairwise, decision):
    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=lambda **kwargs:
        SimpleNamespace(choices=[SimpleNamespace(finish_reason='stop', message=SimpleNamespace(content=decision))]))))
    fn = pairwise.create_pairwise_evaluator(SimpleNamespace(format=lambda **kw: 'judge'), client)
    runs = [SimpleNamespace(id=i, reference_example_id='e', outputs={'output':str(i)}, error=None) for i in (1,2)]
    return fn(runs, SimpleNamespace(id='e', inputs={'code':'fixture'}))['scores']


@pytest.mark.parametrize('decision,expected', [('A', {'1':1.0,'2':0.0}), ('B', {'1':0.0,'2':1.0}), (' tie ', {'1':0.5,'2':0.5})])
def test_explicit_pairwise_decisions(helpers, decision, expected):
    assert judge(helpers[1], decision) == expected


@pytest.mark.parametrize('decision', ['UNABLE', 'A OR B', '', 'invalid'])
def test_invalid_judge_decision_is_not_a_tie_or_win(helpers, decision):
    with pytest.raises(ValueError):
        judge(helpers[1], decision)


@pytest.fixture
def registry(tmp_path):
    module = load('registry_test', '5-gerenciamento-e-versionamento-de-prompts/src/prompt_registry.py')
    p = tmp_path / 'prompts'
    p.mkdir()
    prompt = p / 'prompt.yaml'
    prompt.write_text('id: sample\nversion: 1.0.0\ntemplate: hello\ninput_variables: []\n')
    config = {'agents': {'sample': {'current_version':'1.0.0','path':'prompt.yaml','description':'sample'}}}
    def make(**change):
        config['agents']['sample'].update(change)
        (p / 'registry.yaml').write_text(yaml.safe_dump(config))
        return module.PromptRegistry(str(p))
    return make, prompt


def test_registry_matching_version(registry):
    make, prompt = registry
    assert make().get_prompt('sample').path == prompt


def test_registry_wrong_version(registry):
    make, _ = registry
    with pytest.raises(ValueError):
        make(current_version='2.0.0').get_prompt('sample')


def test_registry_wrong_id(registry):
    make, prompt = registry
    prompt.write_text('id: wrong\nversion: 1.0.0\n')
    with pytest.raises(ValueError):
        make().get_prompt('sample')


def test_registry_path_escape(registry):
    make, prompt = registry
    outside = prompt.parent.parent / 'outside.yaml'
    outside.write_bytes(prompt.read_bytes())
    with pytest.raises(ValueError):
        make(path='../outside.yaml').get_prompt('sample')


def test_registry_absolute_path_rejected(registry):
    make, prompt = registry
    with pytest.raises(ValueError):
        make(path=str(prompt)).get_prompt('sample')
