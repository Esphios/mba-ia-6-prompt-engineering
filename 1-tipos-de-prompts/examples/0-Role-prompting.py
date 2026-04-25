import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


technical_role = """
You are a university professor of computer science.
Explain concepts with formal definitions and pseudocode.
"""

beginner_role = """
You are a high school student starting to learn coding.
Explain concepts with simple words and everyday examples.
"""

task = "Explain recursion in 50 words."

for role in (technical_role, beginner_role):
    prompt = f"{role}\n\nTask: {task}"
    result = invoke_prompt(prompt, model="gpt-4o")
    print_llm_result(prompt, result)
