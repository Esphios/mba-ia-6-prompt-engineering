import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompts = [
    """
You are a senior backend engineer. A junior developer asked how to optimize SQL queries.
Follow the Skeleton of Thought approach:

Step 1: Generate only the skeleton in 3-5 concise bullet points.
Step 2: Expand each bullet point with examples.
""",
    """
You are a software architect. Produce an Architecture Decision Record about choosing PostgreSQL instead of MongoDB.

Follow the Skeleton of Thought approach:
Step 1: Output only the ADR skeleton as section headers.
Step 2: Expand each section with clear content.
""",
]

for prompt in prompts:
    response = invoke_prompt(prompt, model="gpt-4o")
    print_llm_result(prompt, response)
