from utils import invoke_or_exit, print_llm_result, print_metric_table

task = """
Resuma o ticket abaixo para handoff de engenharia:

"Após a última atualização, clientes premium não conseguem salvar alterações no perfil.
O erro acontece mais no app mobile. Ainda não sabemos se o problema está na API ou na camada de validação."
""".strip()

variants = [
    {
        "name": "Prompt curto",
        "prompt": task,
    },
    {
        "name": "Prompt com critérios",
        "prompt": f"""
Você é um engenheiro de software preparando handoff técnico.
Resuma o ticket abaixo em 3 bullets:
- problema principal
- impacto para o usuário
- hipótese inicial de investigação

{task}
""".strip(),
    },
    {
        "name": "Prompt com few-shot e formato",
        "prompt": f"""
Você é um engenheiro de software preparando handoff técnico.
Resuma o ticket abaixo em JSON com:
- summary
- user_impact
- investigation_hint

Exemplo:
Ticket: "Checkout falha para cartões internacionais."
Resposta:
{{"summary":"Falha no checkout com cartões internacionais.","user_impact":"Usuários não concluem compra.","investigation_hint":"Validar integração com gateway e regras antifraude."}}

{task}
""".strip(),
    },
]

results = []
metric_rows = []

for variant in variants:
    response, elapsed = invoke_or_exit(variant["prompt"])
    usage = response.response_metadata.get("token_usage", {})

    results.append((variant["name"], variant["prompt"], response))
    metric_rows.append(
        {
            "name": variant["name"],
            "latency": f"{elapsed:.2f}",
            "input_tokens": str(usage.get("prompt_tokens", "?")),
            "output_tokens": str(usage.get("completion_tokens", "?")),
            "total_tokens": str(usage.get("total_tokens", "?")),
        }
    )

for name, prompt, response in results:
    print_llm_result(
        name,
        prompt,
        response,
        notes=(
            "- observe diferenças nas respostas e nos tokens reportados; não é medição de preço.\n"
            "- não há gabarito de qualidade, controle de cache ou repetição; não inferir causalidade."
        ),
    )

print_metric_table("Observação Única De Latência E Tokens (Não É Benchmark)", metric_rows)
