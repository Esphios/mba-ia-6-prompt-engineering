from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest
import yaml

SPEC = spec_from_file_location('registry_validation', Path(__file__).parents[1] / 'src' / 'prompt_registry.py')
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def fixture_registry(tmp_path, config=None, prompt=None):
    entry = {'current_version': '1.0.0', 'path': 'prompt.yaml', 'description': 'sample'}
    data = {'id': 'sample', 'version': '1.0.0', 'template': 'hello {name}', 'input_variables': ['name']}
    entry.update(config or {})
    data.update(prompt or {})
    (tmp_path / 'registry.yaml').write_text(yaml.safe_dump({'agents': {'sample': entry}}), encoding='utf-8')
    (tmp_path / 'prompt.yaml').write_text(yaml.safe_dump(data), encoding='utf-8')
    return MODULE.PromptRegistry(str(tmp_path))


def test_active_prompts_resolve():
    for name in MODULE.registry.registry['agents']:
        MODULE.registry.get_prompt(name)


def test_duplicate_registry_key(tmp_path):
    fixture_registry(tmp_path)
    path = tmp_path / 'registry.yaml'
    path.write_text('agents: {}\n' + path.read_text(encoding='utf-8'), encoding='utf-8')
    with pytest.raises(ValueError, match='Duplicate YAML key'):
        MODULE.PromptRegistry(str(tmp_path))


def test_duplicate_prompt_key(tmp_path):
    reg = fixture_registry(tmp_path)
    path = tmp_path / 'prompt.yaml'
    path.write_text('id: other\n' + path.read_text(encoding='utf-8'), encoding='utf-8')
    with pytest.raises(ValueError, match='Duplicate YAML key'):
        reg.get_prompt('sample')


@pytest.mark.parametrize('config,prompt,match', [
    ({'current_version': True}, {'version': True}, 'current_version'),
    ({'description': ' '}, {}, 'description'),
    ({'model': 42}, {}, 'model'),
    ({'path': True}, {}, 'path'),
    ({}, {'template': 'hello'}, 'Template variables'),
    ({}, {'input_variables': ['name', 'name']}, 'input_variables'),
    ({}, {'template': '{name.__class__}'}, 'simple placeholders'),
    ({}, {'template': '{name!r}'}, 'simple placeholders'),
    ({}, {'template_format': 'jinja2'}, 'template_format'),
])
def test_invalid_metadata_or_template(tmp_path, config, prompt, match):
    with pytest.raises(ValueError, match=match):
        fixture_registry(tmp_path, config, prompt).get_prompt('sample')


def test_valid_escaped_braces(tmp_path):
    reg = fixture_registry(tmp_path, prompt={'template': '{{literal}} {name}'})
    assert reg.get_prompt('sample').id == 'sample'
