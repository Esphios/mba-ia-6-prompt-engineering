from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import TypedDict, cast

from utils import GENERATED_DIR, print_section, print_table, read_json, require_text, write_json, write_text


class Component(TypedDict):
    name: str
    purpose: str
    depends_on: list[str]
    external: list[str]
    risk: str


class Dependency(TypedDict):
    name: str
    version: str
    status: str


class Project(TypedDict):
    name: str
    components: list[Component]
    dependencies: list[Dependency]


class Artifact(TypedDict):
    name: str
    path: str
    status: str


class Manifest(TypedDict):
    project: str
    created_at: str
    workflow: list[str]
    artifacts: list[Artifact]


PROJECT: Project = {
    "name": "legacy-crm-suite",
    "components": [
        {
            "name": "Billing",
            "purpose": "Emissão de faturas, impostos e conciliação de pagamentos.",
            "depends_on": ["CRM", "Shared"],
            "external": ["payment-gateway"],
            "risk": "alto",
        },
        {
            "name": "CRM",
            "purpose": "Perfil de clientes, ownership comercial e sincronização com HubSpot.",
            "depends_on": ["Shared"],
            "external": ["hubspot", "email-marketing"],
            "risk": "alto",
        },
        {
            "name": "Orders",
            "purpose": "Checkout, promoções, envio e solicitações de reembolso.",
            "depends_on": ["Billing", "Shared"],
            "external": ["shipping-api"],
            "risk": "médio",
        },
        {
            "name": "Shared",
            "purpose": "Service locator, helpers de banco, datas e dinheiro.",
            "depends_on": [],
            "external": ["redis"],
            "risk": "crítico",
        },
    ],
    "dependencies": [
        {"name": "laravel/framework", "version": "6.x", "status": "legado"},
        {"name": "phpunit/phpunit", "version": "8.x", "status": "legado"},
        {"name": "guzzlehttp/guzzle", "version": "6.x", "status": "verificar"},
    ],
}


def build_architecture_report(project: Project) -> str:
    component_lines = [
        f"- **{component['name']}**: {component['purpose']} Risco: {component['risk']}."
        for component in project["components"]
    ]
    return f"""
# Relatório Arquitetural

## Visão geral

O projeto `{project['name']}` é um monolito CRM com módulos de faturamento,
clientes, pedidos e utilitários compartilhados.

## Inventário de componentes

{chr(10).join(component_lines)}

## Riscos iniciais

- `Shared` é usado por todos os demais componentes.
- `Billing` lê dados de CRM e participa do fluxo financeiro.
- `Orders` depende de `Billing`, o que exige cuidado antes de separar checkout e faturamento.
"""


def build_dependency_report(project: Project) -> str:
    rows = [
        f"| {dependency['name']} | {dependency['version']} | {dependency['status']} |"
        for dependency in project["dependencies"]
    ]
    return f"""
# Relatório de Dependências

| Dependência | Versão | Status |
| --- | --- | --- |
{chr(10).join(rows)}

## Observação

Dependências com status `verificar` exigem confirmação em fonte externa antes de
virarem recomendação de atualização.
"""


def build_component_report(component: Component) -> str:
    return f"""
# Componente: {component['name']}

## Objetivo

{component['purpose']}

## Dependências internas

{", ".join(component['depends_on']) if component['depends_on'] else "Nenhuma dependência interna registrada."}

## Integrações externas

{", ".join(component['external']) if component['external'] else "Nenhuma integração externa registrada."}

## Risco de modernização

{component['risk']}
"""


def build_overview(project: Project, manifest: Manifest) -> str:
    completed = [item for item in manifest["artifacts"] if item["status"] == "done"]
    return f"""
# Project Overview

Projeto: `{project['name']}`

Artefatos gerados: {len(completed)}/{len(manifest['artifacts'])}

## Como ler

1. Comece pelo relatório arquitetural.
2. Consulte o relatório de dependências para riscos de stack.
3. Leia os relatórios por componente antes de priorizar mudanças.
"""


def main() -> None:
    base = GENERATED_DIR / "project-state"
    component_dir = base / "components"
    timestamp = datetime.now(timezone.utc).isoformat()

    artifacts: list[Artifact] = []
    architecture_path = write_text(base / "architecture-report.md", build_architecture_report(PROJECT))
    artifacts.append({"name": "architecture-report", "path": str(architecture_path), "status": "done"})

    dependency_path = write_text(base / "dependency-report.md", build_dependency_report(PROJECT))
    artifacts.append({"name": "dependency-report", "path": str(dependency_path), "status": "done"})

    for component in PROJECT["components"]:
        path = write_text(component_dir / f"{component['name'].lower()}-component-report.md", build_component_report(component))
        artifacts.append({"name": f"{component['name']}-component-report", "path": str(path), "status": "done"})

    overview_path = base / "project-overview.md"
    artifacts.append({"name": "project-overview", "path": str(overview_path), "status": "done"})

    manifest: Manifest = {
        "project": PROJECT["name"],
        "created_at": timestamp,
        "workflow": [
            "architecture-report",
            "dependency-report",
            "component-reports",
            "project-overview",
        ],
        "artifacts": artifacts,
    }

    write_text(overview_path, build_overview(PROJECT, manifest))
    manifest_path = write_json(base / "manifest.json", manifest)

    print_section("Project State gerado")
    print(f"Manifesto: {manifest_path}")
    print_table(
        ["Artefato", "Status"],
        [(artifact["name"], artifact["status"]) for artifact in manifest["artifacts"]],
    )

    expected = 3 + len(PROJECT["components"])
    actual = len([artifact for artifact in manifest["artifacts"] if artifact["status"] == "done"])
    print_section("Validação")
    print(f"Artefatos concluídos: {actual}/{expected}")
    if actual != expected:
        raise SystemExit("Manifesto inconsistente: nem todos os artefatos foram gerados.")

    saved_manifest = cast(Manifest, read_json(manifest_path))
    if not isinstance(saved_manifest, dict) or len(saved_manifest.get("artifacts", [])) != expected:
        raise SystemExit("Manifesto salvo não contém a lista esperada de artefatos.")

    for artifact in saved_manifest["artifacts"]:
        require_text(
            Path(artifact["path"]),
            ["#"] if artifact["path"].endswith(".md") else [],
        )

    require_text(overview_path, ["Artefatos gerados: 7/7", "## Como ler"])


if __name__ == "__main__":
    main()
