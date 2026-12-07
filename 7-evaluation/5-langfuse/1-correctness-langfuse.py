"""Set-based findings evaluation; not general code correctness."""
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent
PARENT_DIR = BASE_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.insert(0, str(PARENT_DIR))

from langfuse_helpers import complete_text, distinct_trace_ids
from shared.rubric import _text, _unique_object

DATASET_NAME = "go-ds"
PROMPT_FILE = "prompts/1-correctness-langfuse.yaml"
SEVERITIES = {'critical', 'high', 'medium', 'low'}


def _reject_constant(value):
    raise ValueError(f'Non-standard JSON constant: {value}')


def finding_set(rows):
    if not isinstance(rows, list):
        raise ValueError('Expected findings list')
    result = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError('Expected finding object')
        kind = _text(row.get('type'))
        severity = _text(row.get('severity'))
        if severity not in SEVERITIES:
            raise ValueError('Unknown severity')
        result.add((kind, severity))
    return result


def compare_findings(predicted, expected):
    """Per-example set metrics; undefined ratios use 0; exact match separate."""
    pred, exp = finding_set(predicted), finding_set(expected)
    tp = len(pred & exp)
    precision = tp / len(pred) if pred else 0.0
    recall = tp / len(exp) if exp else 0.0
    f1 = 2 * tp / (len(pred) + len(exp)) if pred or exp else 0.0
    return {'precision': precision, 'recall': recall, 'f1': f1,
            'exact_set_match': float(pred == exp)}


def evaluate_item(item, chain, handler_factory, client, run_name):
    if not isinstance(item.expected_output, dict):
        raise ValueError('Expected reference object')
    expected = item.expected_output.get('findings')
    finding_set(expected)
    if not isinstance(item.input, dict):
        raise ValueError('Expected input object')
    _text(item.input.get('code'))
    handler = handler_factory()
    response = chain.invoke(item.input, config={'callbacks': [handler], 'run_name': run_name})
    parsed = json.loads(complete_text(response), object_pairs_hook=_unique_object,
                        parse_constant=_reject_constant)
    if not isinstance(parsed, dict) or set(parsed) != {'findings'}:
        raise ValueError('Expected JSON object containing only findings')
    scores = compare_findings(parsed['findings'], expected)
    trace_id, = distinct_trace_ids(handler)
    for key, value in scores.items():
        client.create_score(trace_id=trace_id, name=f'findings_{key}', value=value, data_type='NUMERIC')
    return scores


def main():
    import yaml
    from langfuse.langchain import CallbackHandler
    from langchain_openai import ChatOpenAI
    from langchain_core.prompts import ChatPromptTemplate
    from shared.clients import get_langfuse_client

    client = get_langfuse_client()
    with (BASE_DIR / PROMPT_FILE).open(encoding='utf-8') as handle:
        config = yaml.safe_load(handle)
    prompt = ChatPromptTemplate.from_messages([(msg['role'], msg['content']) for msg in config['messages']])
    chain = prompt | ChatOpenAI(model='gpt-4o-mini', temperature=0, use_responses_api=False)
    timestamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    items = list(client.get_dataset(DATASET_NAME).items)
    if not items:
        raise ValueError('Empty dataset')
    try:
        for idx, item in enumerate(items, 1):
            evaluate_item(item, chain, CallbackHandler, client, f'findings_{timestamp}_{idx}')
    finally:
        client.flush()


if __name__ == '__main__':
    main()
