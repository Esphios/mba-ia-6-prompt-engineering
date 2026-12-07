"""Langfuse-specific helper functions."""
from shared.parsers import coerce_text_content
from shared.rubric import _text, validate_judgment


def run_with_chat_prompt(prompt_obj, inputs, oai_client):
    """
    Execute a chat prompt with Langfuse prompt object.

    Args:
        prompt_obj: Langfuse prompt object
        inputs: Input dictionary
        oai_client: OpenAI client

    Returns:
        String response from model
    """
    from shared.clients import get_model_name, get_temperature

    # Compile prompt (Langfuse SDK handles message formatting)
    compiled_prompt = prompt_obj.compile(**inputs)

    response = oai_client.chat.completions.create(
        messages=compiled_prompt,
        model=get_model_name(),
        temperature=get_temperature()
    )

    return coerce_text_content(response.choices[0].message.content)


def run_with_text_prompt(prompt_obj, oai_client, **kwargs):
    """
    Execute a text prompt with Langfuse prompt object.

    Args:
        prompt_obj: Langfuse text prompt object
        oai_client: OpenAI client
        **kwargs: Variables to compile into prompt

    Returns:
        String response from model
    """
    from shared.clients import get_model_name, get_temperature

    # Compile text prompt with variables
    compiled_prompt = prompt_obj.compile(**kwargs)

    response = oai_client.chat.completions.create(
        messages=[{"role": "user", "content": compiled_prompt}],
        model=get_model_name(),
        temperature=get_temperature()
    )

    return coerce_text_content(response.choices[0].message.content)


def parse_judge_response(response_text: str):
    """Reject invalid judge output instead of inventing a tie."""
    return validate_judgment(response_text)


def complete_text(response):
    """Chat Completions contract; require stop metadata and nonempty text."""
    if response.response_metadata.get('finish_reason') != 'stop':
        raise ValueError('Incomplete model response')
    return _text(response.content)


def distinct_trace_ids(*handlers):
    ids = tuple(_text(handler.last_trace_id) for handler in handlers)
    if len(set(ids)) != len(ids):
        raise ValueError('Trace IDs must be distinct')
    return ids


def format_reasoning_summary(reasoning: dict) -> str:
    """
    Format reasoning dictionary into readable string.

    Args:
        reasoning: Reasoning dictionary from judge

    Returns:
        Formatted multi-line string
    """
    lines = []

    # Total scores
    if "score_total_a" in reasoning and "score_total_b" in reasoning:
        lines.append(
            f"Total Scores - A: {reasoning['score_total_a']}/50, "
            f"B: {reasoning['score_total_b']}/50"
        )

    # Final decision
    if "final_decision" in reasoning:
        lines.append(f"\nDecision: {reasoning['final_decision']}")

    # Detailed breakdown of each dimension
    dimensions = [
        ("structural_completeness", "Structural Completeness"),
        ("technical_precision", "Technical Precision"),
        ("clarity_and_utility", "Clarity and Utility"),
        ("reference_alignment", "Reference Alignment"),
        ("conciseness_vs_detail", "Conciseness vs Detail")
    ]

    for key, label in dimensions:
        if key in reasoning:
            dim = reasoning[key]
            score_a = dim.get("score_a", "?")
            score_b = dim.get("score_b", "?")
            justification = dim.get("justification", "")

            lines.append(f"\n{label}: A={score_a}/10, B={score_b}/10")
            if justification:
                lines.append(f"  -> {justification}")

    return "\n".join(lines) if lines else "No reasoning provided"
