from __future__ import annotations

import json
import importlib
import os
from pathlib import Path
from typing import Any, Iterable, Sequence


EXAMPLES_DIR = Path(__file__).resolve().parent
GENERATED_DIR = EXAMPLES_DIR / "generated"


def print_section(title: str) -> None:
    print()
    print("=" * len(title))
    print(title)
    print("=" * len(title))


def print_table(headers: Sequence[str], rows: Iterable[Sequence[object]]) -> None:
    rows_as_text = [[str(cell) for cell in row] for row in rows]
    widths = [len(header) for header in headers]

    for row in rows_as_text:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))

    def render(row: Sequence[str]) -> str:
        return " | ".join(cell.ljust(widths[index]) for index, cell in enumerate(row))

    print(render(headers))
    print("-+-".join("-" * width for width in widths))
    for row in rows_as_text:
        print(render(row))


def write_text(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return path


def write_json(path: Path, payload: object) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def read_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def require_file(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"Arquivo esperado não encontrado: {path}")
    if path.is_file() and path.stat().st_size == 0:
        raise ValueError(f"Arquivo esperado está vazio: {path}")


def require_text(path: Path, expected_snippets: Sequence[str]) -> None:
    require_file(path)
    content = path.read_text(encoding="utf-8")
    missing = [snippet for snippet in expected_snippets if snippet not in content]
    if missing:
        raise ValueError(f"{path} não contém trechos esperados: {', '.join(missing)}")


def estimate_words(text: str) -> int:
    return len([word for word in text.replace("\n", " ").split(" ") if word.strip()])


def load_dotenv_if_available() -> None:
    try:
        dotenv_module = importlib.import_module("dotenv")
    except ModuleNotFoundError:
        return

    load_dotenv = getattr(dotenv_module, "load_dotenv", None)
    if not callable(load_dotenv):
        return
    load_dotenv()


def get_optional_llm(model: str = "gpt-4o-mini", temperature: float = 0) -> Any | None:
    """Return a LangChain chat client only when the student opts in."""
    load_dotenv_if_available()

    if os.getenv("RUN_LLM", "").lower() not in {"1", "true", "yes"}:
        return None

    if not os.getenv("OPENAI_API_KEY"):
        return None

    try:
        langchain_module = importlib.import_module("langchain_openai")
    except ModuleNotFoundError:
        return None

    chat_openai = getattr(langchain_module, "ChatOpenAI", None)
    if not callable(chat_openai):
        return None
    return chat_openai(model=model, temperature=temperature)
