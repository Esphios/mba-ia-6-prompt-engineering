from utils import invoke_or_exit, print_llm_result

task_input = """
Function to analyze:
def normalize_email(email: str) -> str:
    return email.strip().lower()

Task:
Generate unit tests for valid and invalid cases.
""".strip()

messages_mixed = [
    (
        "user",
        f"""
Você é um assistente de engenharia de software.
Seja técnico, direto e não refatore fora do escopo.
Sempre explicite pressupostos quando faltar contexto.
Agora analise a função abaixo e gere testes unitários apenas para os casos mais relevantes.

{task_input}
""".strip(),
    )
]

messages_separated = [
    (
        "system",
        """
Você é um assistente de engenharia de software.
Seja técnico, direto e não refatore fora do escopo.
Sempre explicite pressupostos quando faltar contexto.
""".strip(),
    ),
    (
        "user",
        f"""
Analise a função abaixo e gere testes unitários apenas para os casos mais relevantes.

{task_input}
""".strip(),
    ),
]

mixed_response, _ = invoke_or_exit(messages_mixed)
separated_response, _ = invoke_or_exit(messages_separated)

print_llm_result(
    "Prompt Misturando Regras E Tarefa",
    messages_mixed,
    mixed_response,
    notes=(
        "- tudo chega em um único bloco, o que dificulta separar regras globais do pedido local.\n"
        "- essa forma é mais difícil de manter e reaproveitar."
    ),
)

print_llm_result(
    "System Prompt Separado Do User Prompt",
    messages_separated,
    separated_response,
    notes=(
        "- a divisão explicita comportamento-base e tarefa; autoridade efetiva depende da API, não é segurança.\n"
        "- o exemplo ajuda a enxergar prompt como arquitetura de instrução, não só texto."
    ),
)
