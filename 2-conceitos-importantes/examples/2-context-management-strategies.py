from utils import invoke_messages, print_prompt, print_response


history = """
Sistema: responda como suporte tecnico e preserve restricoes do ambiente.
Usuario: meu sistema falhou na importacao de planilhas CSV.
Assistente: perguntei sobre formato, volume e mensagem de erro.
Usuario: sao 20 mil linhas, alguns campos vazios e encoding ISO-8859-1.
Assistente: investiguei validacao, fila assincrona e retry.
Usuario: a falha acontece so em staging depois do deploy 42.
Assistente: pedi logs do worker e variaveis de ambiente.
Usuario: agora preciso correlacionar com o job de cobranca.
""".strip()

messages = [
    (
        "system",
        """
Voce resume historicos tecnicos para manter contexto em conversas longas.
Preserve fatos acionaveis, restricoes de ambiente e pendencias.
Nao invente causa raiz.
Responda em ate 6 bullets.
""".strip(),
    ),
    (
        "user",
        f"""
Resuma o historico abaixo para reinjetar em uma proxima chamada de LLM.
Depois, liste uma informacao que provavelmente seria perdida se o sistema apenas truncasse as mensagens antigas.

Historico:
{history}
""".strip(),
    ),
]

print("Exemplo com LLM: sumarizacao como alternativa a truncamento\n")
print_prompt("Prompt de sumarizacao", messages)
try:
    response = invoke_messages(messages)
except RuntimeError as exc:
    print(f"\nErro: {exc}")
    raise SystemExit(1) from exc
print_response(response)
print(
    "\nLeitura:\n"
    "- a sumarizacao real preserva uma linha geral para a proxima chamada;\n"
    "- detalhes podem sumir, entao o prompt precisa pedir fatos e restricoes importantes;\n"
    "- esse exemplo requer OPENAI_API_KEY e nao usa resposta simulada."
)
