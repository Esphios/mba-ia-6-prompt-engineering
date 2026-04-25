from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Iterable, Mapping

try:
    from dotenv import load_dotenv
except ImportError:

    def load_dotenv(*_args, **_kwargs) -> bool:
        return False


def load_environment() -> None:
    load_dotenv()


def require_openai_api_key() -> None:
    load_environment()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY nao encontrada. Defina a variavel de ambiente antes de executar este exemplo."
        )


def estimate_tokens(text: str) -> int:
    return max(1, round(len(text.split()) * 1.35))


def stringify_messages(messages: Iterable[tuple[str, str] | Mapping[str, str]]) -> str:
    lines: list[str] = []
    for message in messages:
        if isinstance(message, tuple):
            role, content = message
        else:
            role = message.get("role", "message")
            content = message.get("content", "")
        lines.append(f"[{role.upper()}]\n{content.strip()}")
    return "\n\n".join(lines)


def token_usage(response: object, prompt_text: str) -> dict[str, int]:
    metadata = getattr(response, "response_metadata", {})
    usage = metadata.get("token_usage", {}) if isinstance(metadata, dict) else {}
    content = getattr(response, "content", "")
    content_text = content if isinstance(content, str) else str(content)
    prompt_tokens = int(usage.get("prompt_tokens", estimate_tokens(prompt_text)))
    completion_tokens = int(usage.get("completion_tokens", estimate_tokens(content_text)))
    return {
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": int(usage.get("total_tokens", prompt_tokens + completion_tokens)),
    }


@dataclass(frozen=True)
class TimedResponse:
    content: str
    latency_seconds: float
    usage: dict[str, int]


def invoke_messages(messages: list[tuple[str, str]], model: str = "gpt-4o-mini", temperature: float = 0) -> TimedResponse:
    require_openai_api_key()
    try:
        from langchain_openai import ChatOpenAI
    except ImportError as exc:
        raise RuntimeError(
            "Dependencia langchain-openai nao encontrada. Instale as dependencias com "
            "`python -m pip install -r requirements.txt` ou use o venv do projeto."
        ) from exc

    llm = ChatOpenAI(model=model, temperature=temperature)
    prompt_text = stringify_messages(messages)
    started_at = time.perf_counter()
    try:
        response = llm.invoke(messages)
    except Exception as exc:
        raise RuntimeError(f"Falha ao chamar a LLM ({type(exc).__name__}): {exc}") from exc
    latency = time.perf_counter() - started_at
    content = getattr(response, "content", "")
    return TimedResponse(
        content=content if isinstance(content, str) else str(content),
        latency_seconds=latency,
        usage=token_usage(response, prompt_text),
    )


def print_prompt(title: str, messages: list[tuple[str, str]]) -> None:
    print(f"\n=== {title} ===")
    print(stringify_messages(messages))


def print_response(response: TimedResponse) -> None:
    print("\nLLM RESPONSE:")
    print(response.content)
    print(
        "\nMetricas:"
        f"\n- latencia: {response.latency_seconds:.2f}s"
        f"\n- input tokens: {response.usage['prompt_tokens']}"
        f"\n- output tokens: {response.usage['completion_tokens']}"
        f"\n- total tokens: {response.usage['total_tokens']}"
    )
