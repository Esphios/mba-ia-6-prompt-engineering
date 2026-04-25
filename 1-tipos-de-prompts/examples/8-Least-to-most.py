import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompt = """
You are a senior Go backend engineer.

Problem: We need to design a URL shortener service in Go.

Use the Least-to-Most Prompting method:
1. Start by listing the subproblems as a to-do list.
2. Solve each subproblem from simplest to most complex.
3. Combine the pieces into a final integrated design.

Constraints:
- Short URLs must be unique.
- Must support endpoints to shorten a URL and retrieve the original URL.
- Start with an in-memory store, then mention database scaling.
- Include minimal validation and error handling.
"""

result = invoke_prompt(prompt, model="gpt-4o")
print_llm_result(prompt, result)
