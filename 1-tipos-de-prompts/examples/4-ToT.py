import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompts = [
    """
You are a senior software engineer.
A user reports that the API endpoint `/users` takes 5 seconds to respond.
Think in a Tree of Thought manner:
- Generate at least 3 possible causes for this latency.
- For each cause, reason about likelihood and verification.
- Compare the branches and choose the most plausible hypothesis.
- Finish with a recommended next action.
""",
    """
You are designing a service that processes millions of images daily.
Think in a Tree of Thought manner:
- Generate at least 3 architecture options.
- For each option, reason about scalability, cost, and complexity.
- Compare the options.
- Finish with "Final Answer: " + the chosen option.
""",
    """
You are designing a service that processes millions of images daily.
Think in a Tree of Thought manner:
- Think about at least 3 different architecture options.
- For each option, reason about scalability, cost, and complexity.
- Compare the options.
- Choose the best trade-off and explain why it is superior to the others.
- Finish with "Final Answer: " + the chosen option with 6 words or less.

OUTPUT ONLY THE FINAL ANSWER, WITHOUT ANY OTHER TEXT.
""",
]

for prompt in prompts:
    response = invoke_prompt(prompt, model="gpt-4o")
    print_llm_result(prompt, response)
