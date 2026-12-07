import pytest
import yaml
import test_prompts as static


def render(inputs, expect, variables=None, template=None):
    data = {'id': 'agent-pull-request-creator', 'input_variables': variables or ['changes_summary', 'files_changed', 'breaking_changes'], 'template': template or '{changes_summary}; {files_changed}; **Breaking Changes:** {breaking_changes}'}
    static.test_prompt_rendering_with_test_cases([('case', data, {'inputs': inputs, 'expect_contains': expect})])


def test_missing_required_input():
    with pytest.raises(pytest.fail.Exception, match='missing required'):
        render({'files_changed': 'file.py'}, ['file.py'])


def test_unknown_input():
    with pytest.raises(pytest.fail.Exception, match='unused variables'):
        render({'changes_summary': 'change', 'files_changed': 'file.py', 'typo': 'x'}, ['file.py'])


def test_empty_expectations():
    with pytest.raises(pytest.fail.Exception, match='expect_contains'):
        render({'changes_summary': 'change', 'files_changed': 'file.py'}, [])


def test_optional_default_matches_request():
    render({'changes_summary': 'change', 'files_changed': 'file.py'}, ['**Breaking Changes:** No'])


def test_missing_test_file(tmp_path):
    (tmp_path / 'prompt.yaml').write_text('template: hello', encoding='utf-8')
    with pytest.raises(pytest.fail.Exception, match='Missing prompt or test file'):
        static.prompts_with_tests.__wrapped__(tmp_path, {'agents': {'sample': {'path': 'prompt.yaml'}}})


def test_empty_cases(tmp_path):
    path = tmp_path / 'prompt.tests.yaml'
    path.write_text('cases: []', encoding='utf-8')
    with pytest.raises(AssertionError, match='nonempty'):
        static.test_test_cases_structure([('sample', tmp_path / 'prompt.yaml', path)])


def test_unused_declared_variable(tmp_path):
    path = tmp_path / 'prompt.yaml'
    path.write_text(yaml.safe_dump({'template': 'hello {name}', 'input_variables': ['name', 'unused']}), encoding='utf-8')
    with pytest.raises(pytest.fail.Exception, match='unused variables'):
        static.test_template_variables_consistency([('sample', path)])


def test_escaped_braces(tmp_path):
    path = tmp_path / 'prompt.yaml'
    path.write_text(yaml.safe_dump({'template': '{{literal}} {name}', 'input_variables': ['name']}), encoding='utf-8')
    static.test_template_variables_consistency([('sample', path)])


def test_explicit_optional_override():
    render({'changes_summary': 'change', 'files_changed': 'file.py', 'breaking_changes': ''}, ['file.py'])
