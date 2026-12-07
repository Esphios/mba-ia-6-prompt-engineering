import json
from textwrap import dedent

from utils import invoke_or_exit, print_llm_result

structured_prompt = dedent(
    """
    [Persona e escopo]
    Você é um assistente especializado em Node.js e testes com Jest.
    Não refatore o código original.

    [Objetivo]
    Gerar testes unitários para a função abaixo.

    [Entrada]
    function validateAge(age) {
      return age >= 18;
    }

    [Formato de saída]
    Responda apenas com um objeto JSON. Para um candidato gerado, use exatamente:
    - status: "ok" (candidato, nao execucao dos testes)
    - test_file: string nao vazia com conteudo do teste, nao um caminho
    - coverage_notes: string nao vazia
    - assumptions: lista de strings nao vazias (pode ser vazia)

    [Critérios de qualidade]
    - cobrir caso válido e inválido
    - manter Jest como framework
    - não usar bibliotecas externas

    [Ambiguidades]
    Se a versao suportada e as convencoes do projeto nao estiverem disponiveis,
    declare a limitacao em assumptions para uma proposta independente de versao.
    Se a versao ou o contrato forem essenciais, declare erro.

    [Instruções negativas]
    Não inclua comentários fora do JSON.

    [Tratamento de erro]
    Se a tarefa não puder ser concluída, retorne exatamente um objeto JSON
    com status: "error" e reason: string nao vazia. Nao invente execucao.
    """
).strip()

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate_result(content):
    if not isinstance(content, str):
        raise ValueError("expected textual JSON")
    result = json.loads(content, object_pairs_hook=unique_object)
    if not isinstance(result, dict):
        raise ValueError("expected object")
    if result.get("status") == "error":
        if set(result) != {"status", "reason"} or not nonblank(result["reason"]):
            raise ValueError("invalid error result")
        return result
    if set(result) != {"status", "test_file", "coverage_notes", "assumptions"}:
        raise ValueError("invalid candidate fields")
    if result["status"] != "ok" or not nonblank(result["test_file"]) or not nonblank(result["coverage_notes"]):
        raise ValueError("invalid candidate content")
    if not isinstance(result["assumptions"], list) or not all(map(nonblank, result["assumptions"])):
        raise ValueError("invalid assumptions")
    return result


response, _ = invoke_or_exit(structured_prompt)
try:
    result = validate_result(response.content)
except (ValueError, TypeError, RecursionError):
    print("Resultado rejeitado: contrato JSON invalido.")
    raise SystemExit(1)
if result["status"] == "error":
    print(f"Falha declarada pelo modelo: {result['reason']!r}")
    raise SystemExit(1)

print_llm_result(
    "Candidato Estruturado (nao executado)",
    structured_prompt,
    response,
    notes=(
        "- JSON validado estruturalmente; nao garante validade ou qualidade do codigo.\n"
        "- nenhum arquivo foi gravado nem teste gerado executado."
    ),
)
