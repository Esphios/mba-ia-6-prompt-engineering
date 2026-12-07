"""Pure documentation rubric shared by LangSmith and Langfuse."""
import json

DIMENSIONS = (
    'structural_completeness', 'technical_precision', 'clarity_and_utility',
    'reference_alignment', 'conciseness_vs_detail',
)


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON key')
        result[key] = value
    return result


def _text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Expected nonempty text')
    return value


def _source(value):
    if isinstance(value, dict):
        if not value or any(not isinstance(k, str) or not k.strip() or not isinstance(v, str) for k, v in value.items()):
            raise ValueError('Invalid source files')
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return _text(value)


def _integer(value, maximum):
    if type(value) is not int or not 0 <= value <= maximum:
        raise ValueError('Invalid rubric score')
    return value


def validate_judgment(raw):
    result = json.loads(_text(raw), object_pairs_hook=_unique_object)
    if not isinstance(result, dict) or set(result) != {'decision', 'reasoning'}:
        raise ValueError('Invalid judge response')
    reasoning = result['reasoning']
    if not isinstance(reasoning, dict) or set(reasoning) != set(DIMENSIONS) | {'score_total_a', 'score_total_b', 'final_decision'}:
        raise ValueError('Incomplete rubric')
    a = b = 0
    for key in DIMENSIONS:
        dim = reasoning[key]
        if not isinstance(dim, dict) or set(dim) != {'score_a', 'score_b', 'justification'}:
            raise ValueError('Invalid dimension')
        a += _integer(dim['score_a'], 10)
        b += _integer(dim['score_b'], 10)
        _text(dim['justification'])
    if (_integer(reasoning['score_total_a'], 50), _integer(reasoning['score_total_b'], 50)) != (a, b):
        raise ValueError('Inconsistent totals')
    _text(reasoning['final_decision'])
    decision = 'TIE' if abs(a - b) < 5 else ('A' if a > b else 'B')
    if result['decision'] != decision:
        raise ValueError('Decision contradicts rubric')
    return decision, reasoning


