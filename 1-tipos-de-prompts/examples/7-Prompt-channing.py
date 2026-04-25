import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt


spec_text = """We need a Products API.
Fields: id (uuid), name (string, required), description (string), price (float, > 0), stock (int, >= 0).
We must support list with pagination, create, get by id, update, delete.
"""


def extract_schema_with_prompt(spec: str) -> str:
    prompt = f"""You are a senior backend engineer.
From the following product spec, extract a minimal JSON schema with fields and types.
Only return JSON. No commentary.

Spec:
{spec}
"""
    return invoke_prompt(prompt, model="gpt-4o-mini", temperature=0).content


def design_routes_with_prompt(schema_json: str) -> str:
    prompt = f"""You are a senior Go developer.
Given the JSON schema below, design REST routes and sketch concise Go handlers for CRUD.
Keep it production-oriented and use markdown code blocks where useful.

Schema JSON:
{schema_json}
"""
    return invoke_prompt(prompt, model="gpt-4o", temperature=0).content


def write_commit_message_with_prompt(schema_json: str, routes: str) -> str:
    prompt = f"""You are a pragmatic developer.
Write a single-line conventional commit message summarizing the new API.

Schema:
{schema_json}

Routes and handlers:
{routes}
"""
    return invoke_prompt(prompt, model="gpt-4o-mini", temperature=0).content


schema_json = extract_schema_with_prompt(spec_text)
routes = design_routes_with_prompt(schema_json)
commit = write_commit_message_with_prompt(schema_json, routes)

result_content = f"""# Prompt Chaining Result

## Stage 1 - Schema

```json
{schema_json}
```

## Stage 2 - Routes

{routes}

## Stage 3 - Commit

`{commit.strip()}`

## Leitura do exemplo

Cada estágio tem uma responsabilidade própria: extrair schema, projetar rotas e resumir a mudança.
A saída de um estágio alimenta o próximo, que é o ponto central de prompt chaining.
"""

output_path = Path("prompt_chaining_result.md")
output_path.write_text(result_content, encoding="utf-8")

artifact = output_path.read_text(encoding="utf-8")
required_sections = ["Stage 1 - Schema", "Stage 2 - Routes", "Stage 3 - Commit"]
if not output_path.exists() or not all(section in artifact for section in required_sections):
    raise RuntimeError("O artefato de prompt chaining nao foi gerado corretamente.")

print(f"Resultado salvo em {output_path}")
print(commit.strip())
