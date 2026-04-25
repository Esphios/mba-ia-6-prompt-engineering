import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompts = [
    """
Classify the log severity.

Input: "Disk usage at 85%."
Answer only with INFO, WARNING, or ERROR.
""",
    """
Classify the log severity.

Input: "Disk usage at 85%."
Think step by step about impact, evidence, and expected action.
At the end, give only the final answer after "Answer:".
""",
    """
Question: How many "r" are in the word "strawberry"?
Answer only with the number of "r".
""",
    """
Question: How many "r" are in the word "strawberry"?
Explain step by step by breaking down each letter in bullet points.
Give the final result after "Answer:".
""",
]

for prompt in prompts:
    response = invoke_prompt(prompt, model="gpt-4o")
    print_llm_result(prompt, response)
