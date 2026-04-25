import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt


variants = [
    (
        "zero-shot",
        [
            """
Classify the log severity.
Input: "CPU usage is 95%."
Answer only with INFO, WARNING, or ERROR.
"""
        ],
    ),
    (
        "chain-of-thought",
        [
            """
Classify the log severity.
Input: "CPU usage is 95%."
Think step by step about impact, evidence, and expected action.
At the end, give only the final answer after "Answer:".
"""
        ],
    ),
    (
        "self-consistency",
        [
            """
Classify the log severity.
Input: "CPU usage is 95%."
Reason independently and give the final answer after "Answer:".
"""
            for _ in range(5)
        ],
    ),
]

rows = []
for name, prompts in variants:
    total_input = 0
    total_output = 0
    answers = []
    for prompt in prompts:
        response = invoke_prompt(prompt, model="gpt-4o-mini", temperature=0.2)
        usage = response.response_metadata["token_usage"]
        total_input += usage["prompt_tokens"]
        total_output += usage["completion_tokens"]
        answers.append(response.content.strip().replace("\n", " ")[:80])
    rows.append((name, len(prompts), total_input, total_output, total_input + total_output, answers))

baseline = rows[0][4]

print("Technique | Calls | Input tokens | Output tokens | Total tokens | Relative total")
print("--- | ---: | ---: | ---: | ---: | ---:")
for name, calls, input_tokens, output_tokens, total_tokens, _answers in rows:
    print(f"{name} | {calls} | {input_tokens} | {output_tokens} | {total_tokens} | {total_tokens / baseline:.1f}x")

print("\nAmostras de resposta:")
for name, _calls, _input_tokens, _output_tokens, _total_tokens, answers in rows:
    print(f"- {name}: {answers[0]}")
