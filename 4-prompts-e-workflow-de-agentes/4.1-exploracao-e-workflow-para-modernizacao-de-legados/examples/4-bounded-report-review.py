from __future__ import annotations

from typing import TypedDict

from utils import (
    GENERATED_DIR,
    get_optional_llm,
    llm_skip_reason,
    print_section,
    print_table,
    response_text,
    write_text,
)


class ComponentFacts(TypedDict):
    name: str
    purpose: str
    files: list[str]
    dependencies: list[str]
    external: list[str]
    tests: list[str]
    not_verified: list[str]


class ReviewHistory(TypedDict):
    iteration: int
    missing: list[str]


COMPONENT_FACTS: ComponentFacts = {
    "name": "CRM",
    "purpose": "Perfil de clientes, ownership comercial e sincronização com HubSpot.",
    "files": ["app/CRM/Customer.php", "app/CRM/HubspotSync.php", "app/CRM/OwnerAssignment.php"],
    "dependencies": ["Shared", "redis"],
    "external": ["hubspot", "email-marketing"],
    "tests": ["tests/legacy/customer_owner_assignment_test.php"],
    "not_verified": ["versão exata da API do HubSpot", "cobertura total de testes"],
}


INITIAL_REPORT = """
# Componente: CRM

## Objetivo

Gerencia dados de clientes e integração com HubSpot.

## Riscos

Pode afetar vendas e campanhas.
"""


CRITERIA = {
    "Objetivo": "## Objetivo",
    "Arquivos analisados": "## Arquivos analisados",
    "Dependências internas": "## Dependências internas",
    "Integrações externas": "## Integrações externas",
    "Testes encontrados": "## Testes encontrados",
    "Itens não verificados": "## Itens não verificados",
}


def evaluate(report: str) -> list[str]:
    # Contrato do formato didático: títulos H2 exatos e corpo textual não vazio.
    # Não é parser Markdown geral nem verificador da veracidade do conteúdo.
    bodies: dict[str, list[list[str]]] = {}
    current: list[str] | None = None
    fence: str | None = None
    for raw in report.splitlines():
        line = raw.strip()
        if fence is not None:
            if line.startswith(fence) and not line.strip(fence[0]).strip():
                fence = None
            continue
        if line.startswith(("```", "~~~")):
            fence = line[0] * (len(line) - len(line.lstrip(line[0])))
            continue
        if raw.startswith("#"):
            current = [] if raw.startswith("## ") else None
            if current is not None:
                bodies.setdefault(raw.rstrip(), []).append(current)
        elif current is not None and line:
            current.append(line)
    missing = [
        label for label, marker in CRITERIA.items()
        if len(bodies.get(marker, [])) != 1 or not bodies[marker][0]
    ]
    if "not verified" in report.lower() and "Itens não verificados" in missing:
        missing.append("Tratamento explícito de não verificado")
    return missing

def revise(report: str, missing: list[str]) -> str:
    sections = [report.rstrip()]

    if "Arquivos analisados" in missing:
        sections.append("## Arquivos analisados\n\n" + "\n".join(f"- `{file}`" for file in COMPONENT_FACTS["files"]))
    if "Dependências internas" in missing:
        sections.append("## Dependências internas\n\n" + "\n".join(f"- `{dependency}`" for dependency in COMPONENT_FACTS["dependencies"]))
    if "Integrações externas" in missing:
        sections.append("## Integrações externas\n\n" + "\n".join(f"- `{integration}`" for integration in COMPONENT_FACTS["external"]))
    if "Testes encontrados" in missing:
        sections.append("## Testes encontrados\n\n" + "\n".join(f"- `{test}`" for test in COMPONENT_FACTS["tests"]))
    if "Itens não verificados" in missing:
        sections.append("## Itens não verificados\n\n" + "\n".join(f"- {item}" for item in COMPONENT_FACTS["not_verified"]))

    return "\n\n".join(sections)


def invoke_llm_reviewer(report: str) -> None:
    llm = get_optional_llm()
    if llm is None:
        print(
            "LLM não executado: "
            f"{llm_skip_reason()}. Para obter uma revisão real do relatório final, "
            "defina RUN_LLM=1, OPENAI_API_KEY e instale langchain-openai."
        )
        return

    prompt = f"""
Você é um revisor de Project State para modernização de legados.
Revise o relatório abaixo sem inventar fatos que não estejam no texto.

Critérios:
- confirme se objetivo, arquivos, dependências, integrações, testes e itens não verificados estão claros;
- aponte lacunas concretas;
- não estime prazo;
- responda em pt-BR com no máximo 6 bullets.

Relatório:
{report}
"""

    try:
        review = llm.invoke(prompt)
    except Exception as exc:
        print(f"Chamada ao LLM falhou: {type(exc).__name__}: {exc}")
        return

    print(response_text(review))


def main() -> None:
    max_iterations = 3
    report = INITIAL_REPORT
    history: list[ReviewHistory] = []
    output_dir = GENERATED_DIR / "review-loop"

    for iteration in range(1, max_iterations + 1):
        missing = evaluate(report)
        history.append({"iteration": iteration, "missing": missing})
        write_text(output_dir / f"iteration-{iteration}.md", report)
        if not missing:
            break
        report = revise(report, missing)

    final_missing = evaluate(report)
    final_path = write_text(output_dir / "final-component-report.md", report)

    print_section("Loop de revisão limitado")
    print_table(
        ["Iteração", "Pendências encontradas"],
        [(item["iteration"], ", ".join(item["missing"]) or "-") for item in history],
    )

    print_section("Resultado")
    print(f"Relatório final: {final_path}")
    if final_missing:
        raise SystemExit(f"Pendências restantes após {max_iterations} iterações: {', '.join(final_missing)}")
    else:
        print("Critérios mínimos atendidos sem loop infinito.")

    print_section("Revisão opcional com LLM")
    invoke_llm_reviewer(report)


if __name__ == "__main__":
    main()
