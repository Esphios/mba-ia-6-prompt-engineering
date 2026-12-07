"""Langfuse documentation pairwise evaluation, with a fail-closed rubric."""
from datetime import datetime, timezone
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent
PARENT_DIR = BASE_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.insert(0, str(PARENT_DIR))

from langfuse_helpers import complete_text, distinct_trace_ids, format_reasoning_summary, parse_judge_response
from shared.rubric import _source, _text

DATASET_NAME = 'code-ds'
PROMPT_A_NAME = 'prompt_doc_a'
PROMPT_B_NAME = 'prompt_doc_b'
PROMPT_JUDGE_NAME = 'llm_judge_pairwise'


def langfuse_prompt_to_chain(prompt_obj, llm, expected_variables):
    from langchain_core.prompts import ChatPromptTemplate
    converted = prompt_obj.get_langchain_prompt()
    messages = [('user', converted)] if isinstance(converted, str) else converted
    template = ChatPromptTemplate.from_messages(messages)
    if set(template.input_variables) != set(expected_variables):
        raise ValueError('Prompt variables do not match the evaluation contract')
    return template | llm


def evaluate_item(item, chain_a, chain_b, chain_judge, handler_factory, client, run_name):
    if not isinstance(item.input, dict) or not isinstance(item.expected_output, dict):
        raise ValueError('Expected input and reference objects')
    code = _source(item.input.get('files'))
    reference = _text(item.expected_output.get('reference'))
    handler_a, handler_b = handler_factory(), handler_factory()
    output_a = complete_text(chain_a.invoke(item.input, config={'callbacks': [handler_a], 'run_name': f'{run_name}_A'}))
    output_b = complete_text(chain_b.invoke(item.input, config={'callbacks': [handler_b], 'run_name': f'{run_name}_B'}))
    distinct_trace_ids(handler_a, handler_b)
    handler_judge = handler_factory()
    judge_response = chain_judge.invoke({'code': code, 'reference': reference,
                                         'answer_a': output_a, 'answer_b': output_b},
                                        config={'callbacks': [handler_judge], 'run_name': f'{run_name}_judge'})
    decision, reasoning = parse_judge_response(complete_text(judge_response))
    trace_a, trace_b, trace_j = distinct_trace_ids(handler_a, handler_b, handler_judge)
    comment = format_reasoning_summary(reasoning)
    result_a, result_b = {'A': ('Won', 'Lost'), 'B': ('Lost', 'Won'), 'TIE': ('Tie', 'Tie')}[decision]
    for trace, name, value in ((trace_j, 'Winner', decision), (trace_a, 'Pairwise Result', result_a),
                               (trace_b, 'Pairwise Result', result_b)):
        client.create_score(trace_id=trace, name=name, value=value, data_type='CATEGORICAL', comment=comment)
    return decision


def main():
    from langfuse.langchain import CallbackHandler
    from langchain_openai import ChatOpenAI
    from shared.clients import get_langfuse_client

    client = get_langfuse_client()
    llm = ChatOpenAI(model='gpt-4o-mini', temperature=0.7, use_responses_api=False)
    judge_llm = ChatOpenAI(model='gpt-4o-mini', temperature=0, use_responses_api=False)
    chain_a = langfuse_prompt_to_chain(client.get_prompt(PROMPT_A_NAME, label='production'), llm, {'files'})
    chain_b = langfuse_prompt_to_chain(client.get_prompt(PROMPT_B_NAME, label='production'), llm, {'files'})
    chain_judge = langfuse_prompt_to_chain(client.get_prompt(PROMPT_JUDGE_NAME, label='evaluation'), judge_llm, {'code', 'reference', 'answer_a', 'answer_b'})
    items = list(client.get_dataset(DATASET_NAME).items)
    if not items:
        raise ValueError('Empty dataset')
    timestamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    try:
        for idx, item in enumerate(items, 1):
            decision = evaluate_item(item, chain_a, chain_b, chain_judge, CallbackHandler, client,
                                     f'pairwise_{timestamp}_{idx}')
            print(f'Item {idx}: {decision}')
    finally:
        client.flush()
    print('Local evaluation completed; verify persisted scores in Langfuse.')


if __name__ == '__main__':
    main()
