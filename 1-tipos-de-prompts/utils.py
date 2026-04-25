import os
import re
from dataclasses import dataclass

try:
    from rich.console import Console
    from rich.text import Text
except ImportError:
    Console = None
    Text = None


def load_dotenv_if_available() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv()


@dataclass
class ExampleResponse:
    content: str
    response_metadata: dict[str, dict[str, int]]


def estimate_tokens(text: str) -> int:
    words = re.findall(r"\S+", text)
    return max(1, round(len(words) * 1.35))


def _llm_response_to_example_response(response: object, prompt: str) -> ExampleResponse:
    content = getattr(response, "content", "")
    if not isinstance(content, str):
        content = str(content)

    metadata = getattr(response, "response_metadata", {})
    token_usage = metadata.get("token_usage", {}) if isinstance(metadata, dict) else {}
    prompt_tokens = token_usage.get("prompt_tokens", estimate_tokens(prompt))
    completion_tokens = token_usage.get("completion_tokens", estimate_tokens(content))
    total_tokens = token_usage.get("total_tokens", prompt_tokens + completion_tokens)

    return ExampleResponse(
        content=content,
        response_metadata={
            "token_usage": {
                "prompt_tokens": int(prompt_tokens),
                "completion_tokens": int(completion_tokens),
                "total_tokens": int(total_tokens),
            }
        },
    )


def require_openai_api_key() -> None:
    load_dotenv_if_available()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY nao encontrada. Defina a variavel de ambiente antes de executar os exemplos."
        )


def invoke_prompt(prompt: str, model: str = "gpt-4o", temperature: float = 0) -> ExampleResponse:
    require_openai_api_key()
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model=model, temperature=temperature)
    return _llm_response_to_example_response(llm.invoke(prompt), prompt)


def print_llm_result(prompt: str, response: ExampleResponse) -> None:
    usage = response.response_metadata.get("token_usage", {})
    if Console and Text:
        console = Console()
        console.print(Text("USER PROMPT:", style="bold green"))
        console.print(Text(prompt, style="bold blue"), end="\n\n")
        console.print(Text("LLM RESPONSE:", style="bold green"))
        console.print(Text(response.content, style="bold blue"), end="\n\n")
        console.print(f"[bold white]Input tokens:[/bold white] [bright_black]{usage.get('prompt_tokens', 0)}[/bright_black]")
        console.print(f"[bold white]Output tokens:[/bold white] [bright_black]{usage.get('completion_tokens', 0)}[/bright_black]")
        console.print(f"[bold white]Total tokens:[/bold white] [bright_black]{usage.get('total_tokens', 0)}[/bright_black]")
        console.print(f"[yellow]{'-' * 50} [/yellow]")
        return

    print("USER PROMPT:")
    print(prompt)
    print("\nLLM RESPONSE:")
    print(response.content)
    print(f"\nInput tokens: {usage.get('prompt_tokens', 0)}")
    print(f"Output tokens: {usage.get('completion_tokens', 0)}")
    print(f"Total tokens: {usage.get('total_tokens', 0)}")
    print("-" * 50)
