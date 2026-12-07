import json

from utils import estimate_tokens, invoke_messages, print_prompt, print_response


logs = [
    {"id": "log-1", "message": "INFO healthcheck completed in 12ms"},
    {"id": "log-2", "message": "ERROR database timeout while creating order"},
    {"id": "log-3", "message": "WARN retrying payment webhook"},
    {"id": "log-4", "message": "ERROR SQL missing table users"},
]

stable_system_prompt = """
Voce e um classificador de logs para um workflow de agentes.
Retorne exclusivamente JSONL, uma linha por log.
Cada linha deve conter exatamente id, severity e should_open_issue.
Use severity INFO, WARN ou ERROR, e should_open_issue como booleano JSON.
Nao explique raciocinio.
Use should_open_issue=true apenas para erros que exigem investigacao.
""".strip()

log_block = "\n".join(f"{log['id']}: {log['message']}" for log in logs)
messages = [
    ("system", stable_system_prompt),
    ("user", f"Classifique os logs abaixo em lote:\n\n{log_block}"),
]

single_call_prompt_tokens = sum(
    estimate_tokens(stable_system_prompt) + estimate_tokens(log["id"] + " " + log["message"]) for log in logs
)
batch_prompt_tokens = estimate_tokens(stable_system_prompt) + estimate_tokens(log_block)

print("Exemplo com LLM: batch prompting para classificacao de logs\n")
print("Estimativa antes da chamada:")
print(f"- uma chamada por log repetiria cerca de {single_call_prompt_tokens} tokens de entrada")
print(f"- uma chamada em batch envia cerca de {batch_prompt_tokens} tokens de entrada")
print(f"- diferenca estimada: {single_call_prompt_tokens - batch_prompt_tokens} tokens de entrada\n")

print_prompt("Prompt em batch", messages)
try:
    response = invoke_messages(messages)
except RuntimeError as exc:
    print(f"\nErro: {exc}")
    raise SystemExit(1) from exc
print_response(response)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def validate_results(content, expected_ids):
    """Validate the entire output before it is used downstream."""
    if not isinstance(content, str):
        raise ValueError("result content must be text")
    results = {}
    for line in content.splitlines():
        if not line.strip():
            continue
        row = json.loads(line, object_pairs_hook=unique_object)
        if not isinstance(row, dict) or set(row) != {"id", "severity", "should_open_issue"}:
            raise ValueError("invalid result fields")
        identifier = row["id"]
        if not isinstance(identifier, str) or identifier not in expected_ids or identifier in results:
            raise ValueError("unknown or duplicate result id")
        if row["severity"] not in ("INFO", "WARN", "ERROR") or type(row["should_open_issue"]) is not bool:
            raise ValueError("invalid severity or decision")
        results[identifier] = row
    if set(results) != expected_ids:
        raise ValueError("missing result ids")
    return results


try:
    results = validate_results(response.content, {log["id"] for log in logs})
except (TypeError, ValueError) as exc:
    print(f"Resultado rejeitado: {exc}")
    raise SystemExit(1) from exc
print(f"{len(results)} resultados validados (estrutura e IDs; nao autoriza criar issues).")
print(
    "\nLeitura:\n"
    "- o LLM classifica itens semelhantes em uma unica chamada;\n"
    "- o id permite mapear cada linha JSONL de volta ao log original;\n"
    "- o prefixo estavel e candidato a cache quando a chamada se repete em producao."
)
