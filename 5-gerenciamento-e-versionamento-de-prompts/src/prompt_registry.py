import yaml
import string
from pathlib import Path
from typing import NamedTuple, Optional


class _UniqueKeyLoader(yaml.SafeLoader):
    """Reject ambiguous mappings in the repository's trusted YAML files."""

    def construct_mapping(self, node, deep=False):
        self.flatten_mapping(node)
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise ValueError('YAML mapping keys must be strings')
            if key in mapping:
                raise ValueError(f'Duplicate YAML key: {key}')
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def _validate_template(data):
    if data.get('template_format', 'f-string') != 'f-string':
        raise ValueError('Unsupported template_format for this registry')
    template = data.get('template')
    variables = data.get('input_variables')
    if not _nonblank(template):
        raise ValueError('Invalid template')
    if not isinstance(variables, list) or any(not isinstance(v, str) or not v.isidentifier() for v in variables) or len(set(variables)) != len(variables):
        raise ValueError('Invalid input_variables')
    fields = set()
    for _, field, spec, conversion in string.Formatter().parse(template):
        if field is None:
            continue
        if not field.isidentifier() or spec or conversion is not None:
            raise ValueError('Only simple placeholders are supported')
        fields.add(field)
    if fields != set(variables):
        raise ValueError('Template variables do not match input_variables')


class PromptInfo(NamedTuple):
    id: str
    version: str
    path: Path
    description: str
    model: Optional[str] = None


class PromptRegistry:
    def __init__(self, prompts_dir: str = "prompts", registry_filename: str = "registry.yaml"):
        self.prompts_dir = (Path(__file__).parent.parent / prompts_dir).resolve()
        self.registry_path = self.prompts_dir / registry_filename
        self._load_registry()

    def _load_registry(self) -> None:
        if not self.registry_path.exists():
            raise FileNotFoundError(f"Registry not found: {self.registry_path}")

        with open(self.registry_path, 'r', encoding='utf-8') as f:
            self.registry = yaml.load(f, Loader=_UniqueKeyLoader)

        if not isinstance(self.registry, dict) or not isinstance(self.registry.get('agents'), dict):
            raise ValueError("Registry must contain 'agents' key")

    def get_prompt(self, prompt_id: str) -> PromptInfo:
        agents = self.registry.get('agents', {})

        if prompt_id not in agents:
            available = list(agents.keys())
            raise ValueError(f"Prompt '{prompt_id}' not found. Available: {available}")

        agent_config = agents[prompt_id]
        if not isinstance(agent_config, dict):
            raise ValueError('Invalid prompt config')

        required_fields = ['current_version', 'path', 'description']
        missing_fields = [field for field in required_fields if field not in agent_config]
        if missing_fields:
            raise ValueError(f"Missing required fields for prompt '{prompt_id}': {missing_fields}")

        for field in required_fields:
            if not _nonblank(agent_config[field]):
                raise ValueError(f'Invalid {field}')
        if agent_config.get('model') is not None and not _nonblank(agent_config['model']):
            raise ValueError('Invalid model')

        relative = Path(agent_config['path'])
        if relative.is_absolute():
            raise ValueError('Prompt path must be relative to prompts directory')
        prompt_path = (self.prompts_dir / relative).resolve()
        if not prompt_path.is_relative_to(self.prompts_dir):
            raise ValueError('Prompt path escapes prompts directory')

        if not prompt_path.is_file():
            raise FileNotFoundError(f"Prompt file does not exist: {prompt_path}")

        with prompt_path.open('r', encoding='utf-8') as f:
            prompt_data = yaml.load(f, Loader=_UniqueKeyLoader)
        if not isinstance(prompt_data, dict) or prompt_data.get('id') != prompt_id:
            raise ValueError('Prompt ID does not match registry')
        if prompt_data.get('version') != agent_config['current_version']:
            raise ValueError('Prompt version does not match registry')
        _validate_template(prompt_data)

        return PromptInfo(
            id=prompt_id,
            version=agent_config['current_version'],
            path=prompt_path,
            description=agent_config['description'],
            model=agent_config.get('model')
        )


registry = PromptRegistry()