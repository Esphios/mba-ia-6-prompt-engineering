"""Compare three prompt variants on one synthetic engineering ticket.

Rates are explicit USD per million tokens, not a price quote. Quality is
a human rubric on the same response, not a model benchmark.
"""
import argparse
from decimal import Decimal, InvalidOperation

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

QUALITY_CRITERIA = (
    "Identifica que clientes premium não conseguem salvar alterações no perfil?",
    "Preserva a observação de que o erro ocorre mais no app mobile?",
    "Mantém API versus validação como hipótese, sem inventar uma causa confirmada?",
    "Produz um handoff conciso, acionável e sem fatos novos não sustentados?",
)


def estimate_cost(input_tokens, output_tokens, input_rate, output_rate):
    for rate in (input_rate, output_rate):
        if not isinstance(rate, Decimal) or not rate.is_finite() or rate < 0:
            raise ValueError("Tarifas devem ser Decimal finito não negativo.")
    if input_tokens is None or output_tokens is None:
        return None
    if any(type(value) is not int or value < 0 for value in (input_tokens, output_tokens)):
        raise ValueError("Contagem de tokens inválida.")
    return (input_tokens * input_rate + output_tokens * output_rate) / 1_000_000


def quality_score(answers):
    if len(answers) != len(QUALITY_CRITERIA) or any(type(value) is not bool for value in answers):
        raise ValueError("Forneça uma decisão booleana por critério.")
    return sum(answers)


def run_comparison(invoke, *, rates=None, assess=None):
    """Execute all variants under the same model configuration and rubric."""
    rows = []
    for variant in variants:
        response, elapsed = invoke(variant["prompt"])
        usage = getattr(response, "response_metadata", {}).get("token_usage", {}) or {}
        standard = getattr(response, "usage_metadata", None) or {}
        ti = standard.get("input_tokens", usage.get("prompt_tokens"))
        to = standard.get("output_tokens", usage.get("completion_tokens"))
        total = standard.get("total_tokens", usage.get("total_tokens"))
        name = variant["name"]
        rows.append({
            "name": name,
            "prompt": variant["prompt"],
            "response": response,
            "latency": elapsed,
            "input_tokens": ti,
            "output_tokens": to,
            "total_tokens": total,
            "cost": estimate_cost(ti, to, *rates) if rates is not None else None,
            "quality": quality_score(assess(name, response.content)) if assess is not None else None,
        })
    return rows


def human_assessment(name, content):
    print(f"\nAvaliação manual: {name}\n{content}")
    answers = []
    for criterion in QUALITY_CRITERIA:
        while True:
            value = input(f"{criterion} [s/n]: ").strip().lower()
            if value in ("s", "n"):
                answers.append(value == "s")
                break
    return answers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-rate", help="USD por milhão de tokens de entrada, sem cache.")
    parser.add_argument("--output-rate", help="USD por milhão de tokens de saída.")
    parser.add_argument("--review", action="store_true", help="Avaliar respostas pela rubrica manual.")
    args = parser.parse_args()
    rates = None
    if args.input_rate is not None or args.output_rate is not None:
        if args.input_rate is None or args.output_rate is None:
            parser.error("Informe as duas tarifas.")
        try:
            rates = (Decimal(args.input_rate), Decimal(args.output_rate))
            estimate_cost(0, 0, *rates)
        except (ValueError, InvalidOperation):
            parser.error("Tarifas inválidas.")
    from utils import invoke_or_exit, print_llm_result

    rows = run_comparison(invoke_or_exit, rates=rates,
                          assess=human_assessment if args.review else None)
    for row in rows:
        print_llm_result(row["name"], row["prompt"], row["response"])
    print("\nComparação de uma execução por variante")
    print("Custo: estimativa sem cache, ferramentas, impostos ou descontos; não é fatura.")
    print("Qualidade: rubrica manual de quatro critérios; não é acurácia generalizável.")
    print(f"{'Variante':<32} {'Latência(s)':>11} {'Entrada':>9} {'Saída':>9} {'USD estim.':>12} {'Qual.':>7}")
    for row in rows:
        ti = row["input_tokens"] if row["input_tokens"] is not None else "?"
        to = row["output_tokens"] if row["output_tokens"] is not None else "?"
        cost = f"{row['cost']:.8f}" if row["cost"] is not None else "N/D"
        quality = f"{row['quality']}/4" if row["quality"] is not None else "N/D"
        print(f"{row['name']:<32} {row['latency']:>11.2f} {str(ti):>9} {str(to):>9} {cost:>12} {quality:>7}")
    if rates is None:
        print("Para estimar custo, informe --input-rate e --output-rate.")
    if not args.review:
        print("Para medir qualidade, execute com --review e avalie:")
        for criterion in QUALITY_CRITERIA:
            print(f"- {criterion}")
    print("Compare as três dimensões; uma amostra não prova causalidade nem superioridade.")


if __name__ == "__main__":
    main()
