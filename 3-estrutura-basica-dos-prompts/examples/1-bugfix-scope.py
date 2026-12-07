from utils import invoke_or_exit, print_llm_result

bug_context = """
Repository context:
- Service: customer-access-api
- Goal: fix a production bug with minimal diff
- Rule: reviewers reject refactors outside scope

Function:
def is_eligible(age: int) -> bool:
    return age > 18

Bug report:
Users with exactly 18 years old should be eligible, but they are being rejected.
""".strip()

messages_vague = [
    ("user", f"Valide a função, entenda o problema e faça a correção para mim.\n\n{bug_context}"),
]

messages_scoped = [
    (
        "system",
        """
Você é um engenheiro de software sênior especializado em correções cirúrgicas.
Corrija apenas o bug relatado.
Não refatore arquivos adjacentes.
Não mude nomenclatura sem necessidade.
Explique pressupostos explicitamente.
""".strip(),
    ),
    (
        "user",
        f"""
Analise o bug abaixo e responda em 3 blocos:
1. causa raiz
2. patch mínimo sugerido
3. riscos ou pressupostos

{bug_context}
""".strip(),
    ),
]

vague_response, _ = invoke_or_exit(messages_vague)
scoped_response, _ = invoke_or_exit(messages_scoped)

print_llm_result(
    "Prompt Vago",
    messages_vague,
    vague_response,
    notes=(
        "- o pedido é amplo e deixa espaço para a IA extrapolar o escopo.\n"
        "- o estudante consegue observar se a resposta começa a sugerir mudanças além do bug."
    ),
)

print_llm_result(
    "Prompt Com Escopo Delimitado",
    messages_scoped,
    scoped_response,
    notes=(
        "- o prompt forte restringe comportamento, formato e foco.\n"
        "- uma comparação ilustrativa permite observar possível ruído; não prova aderência, patch correto ou teste executado."
    ),
)
