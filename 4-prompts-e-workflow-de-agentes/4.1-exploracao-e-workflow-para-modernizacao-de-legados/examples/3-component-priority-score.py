from __future__ import annotations

import csv
from pathlib import Path
from typing import TypedDict

from utils import GENERATED_DIR, print_section, print_table, require_text, write_text


class ComponentInput(TypedDict):
    name: str
    depends_on: list[str]
    business_criticality: int
    external_integrations: int
    stale_dependencies: int
    test_coverage: int
    business_rules: int


class ScoredComponent(TypedDict):
    name: str
    afferent: int
    efferent: int
    criticality: int
    coverage: int
    score: float
    recommendation: str


COMPONENTS: list[ComponentInput] = [
    {
        "name": "Shared",
        "depends_on": [],
        "business_criticality": 5,
        "external_integrations": 1,
        "stale_dependencies": 2,
        "test_coverage": 25,
        "business_rules": 2,
    },
    {
        "name": "CRM",
        "depends_on": ["Shared"],
        "business_criticality": 4,
        "external_integrations": 2,
        "stale_dependencies": 3,
        "test_coverage": 42,
        "business_rules": 8,
    },
    {
        "name": "Billing",
        "depends_on": ["CRM", "Shared"],
        "business_criticality": 5,
        "external_integrations": 1,
        "stale_dependencies": 2,
        "test_coverage": 38,
        "business_rules": 11,
    },
    {
        "name": "Orders",
        "depends_on": ["Billing", "Shared"],
        "business_criticality": 4,
        "external_integrations": 1,
        "stale_dependencies": 1,
        "test_coverage": 55,
        "business_rules": 7,
    },
    {
        "name": "Reporting",
        "depends_on": ["CRM", "Billing", "Shared"],
        "business_criticality": 2,
        "external_integrations": 0,
        "stale_dependencies": 1,
        "test_coverage": 70,
        "business_rules": 3,
    },
]


def calculate_afferent_coupling(components: list[ComponentInput]) -> dict[str, int]:
    names = {component["name"] for component in components}
    afferent = {name: 0 for name in names}
    for component in components:
        for dependency in component["depends_on"]:
            if dependency in afferent:
                afferent[dependency] += 1
    return afferent


def score_component(component: ComponentInput, afferent: int) -> ScoredComponent:
    efferent = len(component["depends_on"])
    uncovered = max(0, 100 - component["test_coverage"]) / 25
    score = (
        afferent * 2.2
        + efferent * 1.1
        + component["business_criticality"] * 2.0
        + component["external_integrations"] * 1.5
        + component["stale_dependencies"] * 1.2
        + component["business_rules"] * 0.35
        + uncovered
    )
    if afferent >= 3:
        recommendation = "estabilizar contrato antes de extrair"
    elif efferent >= 3:
        recommendation = "reduzir dependências antes de migrar"
    elif score >= 16:
        recommendation = "analisar em profundidade"
    else:
        recommendation = "candidato a modernização inicial"

    return {
        "name": component["name"],
        "afferent": afferent,
        "efferent": efferent,
        "criticality": component["business_criticality"],
        "coverage": component["test_coverage"],
        "score": round(score, 2),
        "recommendation": recommendation,
    }


def write_csv(path: Path, rows: list[ScoredComponent]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def validate_outputs(csv_path: Path, md_path: Path, expected_rows: int) -> None:
    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != expected_rows:
        raise SystemExit(f"CSV deveria conter {expected_rows} linhas, mas contém {len(rows)}.")
    if rows[0]["name"] != "Billing":
        raise SystemExit("Ranking inesperado: Billing deveria aparecer primeiro neste cenário.")
    require_text(md_path, ["# Priorização de Componentes", "| Componente | Aferente | Eferente | Score | Recomendação |"])


def main() -> None:
    afferent = calculate_afferent_coupling(COMPONENTS)
    ranked = sorted(
        [score_component(component, afferent[component["name"]]) for component in COMPONENTS],
        key=lambda row: row["score"],
        reverse=True,
    )

    output_dir = GENERATED_DIR / "priority"
    csv_path = output_dir / "component-priority.csv"
    md_path = output_dir / "component-priority.md"
    write_csv(csv_path, ranked)

    markdown_rows = [
        f"| {row['name']} | {row['afferent']} | {row['efferent']} | {row['score']} | {row['recommendation']} |"
        for row in ranked
    ]
    write_text(
        md_path,
        f"""
# Priorização de Componentes

| Componente | Aferente | Eferente | Score | Recomendação |
| --- | ---: | ---: | ---: | --- |
{chr(10).join(markdown_rows)}
""",
    )

    print_section("Ranking de risco para modernização")
    print_table(
        ["Componente", "Aferente", "Eferente", "Score", "Recomendação"],
        [
            [row["name"], row["afferent"], row["efferent"], row["score"], row["recommendation"]]
            for row in ranked
        ],
    )

    print_section("Artefatos")
    print(f"CSV: {csv_path}")
    print(f"Markdown: {md_path}")
    validate_outputs(csv_path, md_path, expected_rows=len(COMPONENTS))


if __name__ == "__main__":
    main()
