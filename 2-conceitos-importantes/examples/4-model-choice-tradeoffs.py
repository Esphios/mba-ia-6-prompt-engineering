from utils import invoke_messages, print_prompt, print_response


task_brief = """
Voce esta desenhando um sistema que processa 50.000 logs por dia.
Cada log deve ser classificado como info, warning ou error.
Apenas erros reais devem abrir issue.
O volume e alto, a tolerancia a falso positivo e media, e o prompt precisa retornar JSONL compacto.
""".strip()

messages = [
    (
        "system",
        """
Voce e um arquiteto de solucoes com LLM.
Recomende o tipo de modelo para uma etapa especifica.
Nao escolha automaticamente o modelo mais forte.
Considere qualidade, custo, latencia, volume e tamanho do contexto.
""".strip(),
    ),
    (
        "user",
        f"""
Analise a tarefa abaixo e responda em 4 blocos:
1. modelo recomendado: menor, intermediario ou maior
2. justificativa operacional
3. risco se o modelo escolhido for fraco demais
4. ajuste de prompt para reduzir custo

Tarefa:
{task_brief}
""".strip(),
    ),
]

print("Exemplo com LLM: escolha de modelo como decisao operacional\n")
print_prompt("Prompt de trade-off", messages)
try:
    response = invoke_messages(messages)
except RuntimeError as exc:
    print(f"\nErro: {exc}")
    raise SystemExit(1) from exc
print_response(response)
print(
    "\nLeitura:\n"
    "- o objetivo e observar a justificativa do modelo, nao so um score local;\n"
    "- a resposta deve conectar volume, custo, latencia e estrutura do prompt;\n"
    "- para comparar modelos de verdade, altere o parametro model em invoke_messages."
)
