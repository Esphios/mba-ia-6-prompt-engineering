from __future__ import annotations

from typing import TypedDict

from utils import estimate_words, get_optional_llm, llm_skip_reason, print_section, print_table, response_text


class PromptAudit(TypedDict):
    prompt: str
    palavras: int
    score: int
    total: int
    criterios_atendidos: str
    faltas: str


CODEBASE_SNAPSHOT = """
Repository: legacy-crm-suite
Stack: PHP 7.4, Laravel 6, MySQL, Redis, cron workers, jQuery admin screens.

Folders:
- app/Billing: invoice creation, tax calculation, payment reconciliation.
- app/CRM: customer profile, HubSpot sync, account ownership, sales notes.
- app/Orders: checkout, promotions, shipment status, refund requests.
- app/Shared: database helpers, global service locator, date and money utilities.
- tests/legacy: old PHPUnit tests grouped by bugfix ticket, not by component.

Known issues:
- Billing reads customer segment from CRM tables directly.
- Orders writes discount data used later by Billing.
- CRM has HubSpot and email marketing integrations.
- Shared contains helpers used by every folder.
- README still mentions a retired SOAP integration.
"""


NAIVE_PROMPT = f"""
Analyze this legacy project and tell me how to modernize it.

{CODEBASE_SNAPSHOT}
"""


SYSTEM_PROMPT = """
You are an architecture analyst preparing the first Project State for legacy modernization.
Work from evidence in the supplied repository snapshot. Do not invent missing facts.
When a fact cannot be verified from the snapshot, mark it as "not verified".
"""


STRUCTURED_USER_PROMPT = f"""
Create an architecture report for the repository snapshot below.

Required output sections:
1. Executive summary
2. Component inventory
3. Critical coupling and data ownership risks
4. External integrations
5. Test coverage risks
6. Modernization questions that must be answered before planning
7. Assumptions and not-verified items

Coverage rules:
- Cover every component listed in the folder inventory: Billing, CRM, Orders and Shared.
- Distinguish afferent coupling from efferent coupling when evidence allows.
- Ignore retired or stale documentation unless it creates a modernization risk.
- Keep recommendations out of scope; this is Project State, not the final modernization plan.

Repository snapshot:
{CODEBASE_SNAPSHOT}
"""


def audit_prompt(name: str, prompt: str, *, split_roles: bool) -> PromptAudit:
    checks = {
        "papéis separados": split_roles,
        "seções obrigatórias": "Required output sections" in prompt,
        "regra de cobertura": "Cover every component" in prompt,
        "não inventar": "not verified" in prompt or "cannot be verified" in prompt,
        "escopo negativo": "out of scope" in prompt or "Ignore" in prompt,
        "conceito de acoplamento": "afferent" in prompt and "efferent" in prompt,
    }
    return {
        "prompt": name,
        "palavras": estimate_words(prompt),
        "score": sum(checks.values()),
        "total": len(checks),
        "criterios_atendidos": f"{sum(checks.values())}/{len(checks)}",
        "faltas": ", ".join(label for label, passed in checks.items() if not passed) or "-",
    }


def validate_audits(naive_audit: PromptAudit, structured_audit: PromptAudit) -> None:
    if structured_audit["score"] != structured_audit["total"]:
        raise SystemExit("O prompt estruturado não atende todos os critérios definidos.")
    if naive_audit["score"] >= structured_audit["score"]:
        raise SystemExit("A comparação não evidencia melhoria do prompt estruturado.")


def invoke_if_enabled() -> None:
    llm = get_optional_llm()
    if llm is None:
        print(
            "LLM não executado: "
            f"{llm_skip_reason()}. Para comparar respostas reais, defina RUN_LLM=1, "
            "OPENAI_API_KEY e instale langchain-openai."
        )
        return

    try:
        print_section("Resposta do prompt vago")
        naive_response = llm.invoke(NAIVE_PROMPT)
        print(response_text(naive_response))

        print_section("Resposta do prompt estruturado")
        structured_response = llm.invoke(
            [
                ("system", SYSTEM_PROMPT),
                ("user", STRUCTURED_USER_PROMPT),
            ]
        )
        print(response_text(structured_response))
    except Exception as exc:
        print(f"Chamada ao LLM falhou: {type(exc).__name__}: {exc}")


def main() -> None:
    naive_audit = audit_prompt("vago", NAIVE_PROMPT, split_roles=False)
    structured_audit = audit_prompt(
        "estruturado",
        SYSTEM_PROMPT + "\n" + STRUCTURED_USER_PROMPT,
        split_roles=True,
    )
    validate_audits(naive_audit, structured_audit)

    print_section("Comparação de prompts para relatório arquitetural")
    print_table(
        ["Prompt", "Palavras", "Critérios atendidos", "Faltas"],
        [
            [naive_audit["prompt"], naive_audit["palavras"], naive_audit["criterios_atendidos"], naive_audit["faltas"]],
            [
                structured_audit["prompt"],
                structured_audit["palavras"],
                structured_audit["criterios_atendidos"],
                structured_audit["faltas"],
            ],
        ],
    )

    print_section("Prompt estruturado usado no exemplo")
    print("SYSTEM:")
    print(SYSTEM_PROMPT.strip())
    print("\nUSER:")
    print(STRUCTURED_USER_PROMPT.strip())

    print_section("Execução opcional com LLM")
    invoke_if_enabled()


if __name__ == "__main__":
    main()
