from dataclasses import dataclass
from textwrap import dedent


@dataclass(frozen=True)
class ContextPart:
    name: str
    content: str
    required: bool = True


def estimate_tokens(text: str) -> int:
    """Estimativa didatica: suficiente para comparar cenarios, nao para billing."""
    return len(text.replace("\n", " ").split())


def attention_work_units(tokens: int) -> int:
    return tokens * tokens


def print_budget(parts: list[ContextPart], window_limit: int, output_reserve: int = 10) -> None:
    if type(window_limit) is not int or type(output_reserve) is not int or not 0 <= output_reserve <= window_limit:
        raise ValueError("invalid didactic budget")
    print(f"Limite didatico da janela: {window_limit} tokens aproximados\n")
    total = 0
    for part in parts:
        count = estimate_tokens(part.content)
        total += count
        marker = "obrigatorio" if part.required else "opcional"
        print(f"{part.name:>12}: {count:>3} tokens ({marker})")

    overflow = max(total + output_reserve - window_limit, 0)
    print(f"\nEntrada aproximada: {total} tokens")
    print(f"Reserva didatica de saida: {output_reserve} tokens")
    print(f"Excesso sobre a janela: {overflow} tokens")
    print(f"Pares de atencao densa ilustrativos: {attention_work_units(total):,}")


parts = [
    ContextPart("system", "Voce e um assistente tecnico focado em analise de codigo e arquitetura."),
    ContextPart(
        "historico",
        dedent(
            """
            Usuario: explique a regra do modulo de faturamento.
            Assistente: explicou faturamento.
            Usuario: agora compare com cobranca recorrente e detalhe edge cases.
            Assistente: pediu contrato esperado e exemplos de falha.
            Usuario: o erro ocorre apenas em clientes com cupom e trial vencido.
            """
        ).strip(),
    ),
    ContextPart(
        "codigo",
        dedent(
            """
            def charge_subscription(customer, amount, status, coupon):
                if status != "active":
                    raise ValueError("inactive subscription")
                if coupon and customer.trial_expired:
                    return {"review": True, "reason": "coupon_after_trial"}
                return {"customer": customer.id, "amount": amount}
            """
        ).strip(),
    ),
    ContextPart(
        "politica",
        "Politica comercial: cupons podem ser aplicados depois do trial somente com aprovacao manual.",
    ),
    ContextPart(
        "doc_extra",
        "A interface de demonstracao usa um tema visual azul.",
        required=False,
    ),
    ContextPart(
        "pergunta",
        "Quais partes ainda faltam para documentar esse fluxo sem perder a restricao do cupom?",
    ),
]

print("Exemplo: janela de contexto, custo relativo e orcamento de tokens\n")
print_budget(parts, window_limit=70)

compact_parts = [part for part in parts if part.required]
print("\nCenario apos remover contexto opcional:\n")
print_budget(compact_parts, window_limit=70)

print(
    "\nLeitura:\n"
    "- a pergunta isolada e pequena, mas a soma do contexto pode estourar a janela;\n"
    "- a contagem de palavras e a reserva de saida sao didaticas, nao medem tokens ou latencia reais;\n"
    "- preserve a politica obrigatoria; se ainda houver excesso, nao envie o prompt sem nova estrategia."
)
