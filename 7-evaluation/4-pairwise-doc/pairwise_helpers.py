"""Documentation pairwise evaluation with a fail-closed rubric contract."""
from typing import Optional, Sequence

from langsmith.evaluation import comparison_evaluator
from langsmith.schemas import Example, Run

from shared.rubric import DIMENSIONS, _source, _text, validate_judgment


def create_pairwise_judge(judge_prompt_obj, oai_client):
    from shared.clients import get_model_name, get_temperature

    @comparison_evaluator
    def pairwise_judge(runs: Sequence[Run], example: Optional[Example] = None) -> dict:
        if len(runs) != 2 or example is None or getattr(example, 'id', None) is None:
            raise ValueError('Expected two runs and a reference example')
        ids = [str(run.id) for run in runs if getattr(run, 'id', None) is not None]
        if len(ids) != 2 or len(set(ids)) != 2 or any(not x.strip() for x in ids):
            raise ValueError('Expected distinct run IDs')
        answers = []
        for run in runs:
            if getattr(run, 'error', None) or str(getattr(run, 'reference_example_id', None)) != str(example.id):
                raise ValueError('Failed or mismatched run')
            answers.append(_text((run.outputs or {}).get('output')))
        code = _source((example.inputs or {}).get('files'))
        reference = _text((example.outputs or {}).get('reference'))
        prompt = judge_prompt_obj.format(code=code, answer_a=answers[0], answer_b=answers[1], reference=reference)
        response = oai_client.chat.completions.create(
            messages=[{'role': 'user', 'content': prompt}],
            model=get_model_name(), temperature=get_temperature(),
        )
        if len(response.choices) != 1 or response.choices[0].finish_reason != 'stop':
            raise ValueError('Incomplete judge response')
        decision, reasoning = validate_judgment(response.choices[0].message.content)
        scores = {'A': (1.0, 0.0), 'B': (0.0, 1.0), 'TIE': (0.5, 0.5)}[decision]
        return {'key': 'ranked_preference', 'scores': dict(zip(ids, scores, strict=True)),
                'comment': format_reasoning_as_text(decision, reasoning)}

    return pairwise_judge


def format_reasoning_as_text(decision, reasoning):
    lines = [f'DECISION: {decision}',
             f"TOTAL SCORES: A={reasoning['score_total_a']}/50 B={reasoning['score_total_b']}/50"]
    for key in DIMENSIONS:
        dim = reasoning[key]
        lines.append(f"{key}: A={dim['score_a']}/10 B={dim['score_b']}/10: {dim['justification']}")
    lines.append(reasoning['final_decision'])
    return '\n'.join(lines)
