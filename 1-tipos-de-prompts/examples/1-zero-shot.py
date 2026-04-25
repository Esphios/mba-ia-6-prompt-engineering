import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompts = [
    "What's Brazil's capital?",
    """
Find the user intent in the following text:
I'm looking for a restaurant around Sao Paulo with a good rating for Japanese food.
""",
    "What's Brazil's capital? Respond only with the city name.",
]

for prompt in prompts:
    response = invoke_prompt(prompt, model="gpt-4o-mini")
    print_llm_result(prompt, response)
