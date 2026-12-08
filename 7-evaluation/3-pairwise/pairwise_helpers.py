"""Helpers for pairwise evaluation."""
from typing import Optional, Sequence

from langsmith.evaluation import comparison_evaluator
from langsmith.schemas import Example, Run

def create_pairwise_evaluator(judge_prompt_obj, oai_client):
    """
    Create pairwise evaluator function for evaluate_comparative.

    Args:
        judge_prompt_obj: Judge prompt template (PromptTemplate)
        oai_client: OpenAI client

    Returns:
        Evaluator function accepting two runs and their shared reference example.

    The evaluator returns scores keyed by distinct run IDs:
    - 1.0 and 0.0 if A is better
    - 0.0 and 1.0 if B is better
    - 0.5 and 0.5 if tie

    Example:
        >>> from shared.prompts import load_yaml_prompt
        >>> from shared.clients import get_openai_client
        >>>
        >>> judge = load_yaml_prompt("pairwise_judge.yaml")
        >>> client = get_openai_client()
        >>> evaluator = create_pairwise_evaluator(judge, client)
        >>>
        >>> # Use in evaluate_comparative
        >>> results = evaluate_comparative(
        ...     [exp_a, exp_b],
        ...     evaluators=[evaluator]
        ... )
    """
    from shared.clients import get_model_name, get_temperature

    @comparison_evaluator
    def evaluate_pairwise(runs: Sequence[Run], example: Optional[Example] = None) -> dict:
        """Pairwise comparison evaluator."""
        if len(runs) != 2 or example is None or not str(getattr(example, "id", "") or "").strip():
            raise ValueError("Expected exactly two runs and their reference example")
        ids = [str(getattr(run, "id", "") or "") for run in runs]
        if any(not value.strip() for value in ids) or len(set(ids)) != 2:
            raise ValueError("Expected distinct nonempty run IDs")
        inputs = example.inputs
        code = inputs.get("code") if isinstance(inputs, dict) else None
        if not isinstance(code, str) or not code.strip():
            raise ValueError("Reference example requires nonempty source code")
        answers = []
        for run in runs:
            if getattr(run, "error", None) or str(getattr(run, "reference_example_id", None)) != str(example.id):
                raise ValueError("Failed or mismatched run")
            outputs = getattr(run, "outputs", None)
            answer = outputs.get("output") if isinstance(outputs, dict) else None
            if not isinstance(answer, str) or not answer.strip():
                raise ValueError("Run requires nonempty text output")
            answers.append(answer)
        answer_a, answer_b = answers

        # Format judge prompt
        judge_prompt = judge_prompt_obj.format(
            code=code,
            answer_a=answer_a,
            answer_b=answer_b
        )

        # Get judge decision
        response = oai_client.chat.completions.create(
            messages=[{"role": "user", "content": judge_prompt}],
            model=get_model_name(),
            temperature=get_temperature()
        )

        if len(response.choices) != 1 or response.choices[0].finish_reason != "stop":
            raise ValueError("Incomplete or ambiguous judge response")
        content = response.choices[0].message.content
        if not isinstance(content, str):
            raise ValueError("Judge response must be text")
        decision = content.strip().upper()

        # Parse decision
        if decision == "A":
            scores = {str(runs[0].id): 1.0, str(runs[1].id): 0.0}
        elif decision == "B":
            scores = {str(runs[0].id): 0.0, str(runs[1].id): 1.0}
        elif decision == "TIE":
            scores = {str(runs[0].id): 0.5, str(runs[1].id): 0.5}
        else:
            raise ValueError("Judge must return exactly A, B or TIE")

        return {"key": "ranked_preference", "scores": scores}

    return evaluate_pairwise
