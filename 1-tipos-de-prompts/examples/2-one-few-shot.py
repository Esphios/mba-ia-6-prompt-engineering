import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompts = [
    """
EXAMPLE:
Question: What's France's capital?
Response: Paris

Question: What's Brazil's capital?
Response:
""",
    """
Classify the log severity.

Example:
Input: "Database connection lost at 10:34."
Output: ERROR

Now classify:
Input: "Disk usage at 85%."
Output:
""",
    """
Classify the log severity.

Example 1:
Input: "Database connection lost at 10:34."
Output: ERROR

Example 2:
Input: "Disk usage at 85%."
Output: WARNING

Example 3:
Input: "User logged in successfully."
Output: INFO

Now classify:
Input: "CPU usage is 95%."
Output:
""",
    """
Classify the log severity.

Example 1:
Input: "Disk usage at 85%."
Output: WARNING

Example 2:
Input: "Disk usage at 90%."
Output: ERROR

Example 3:
Input: "High memory usage detected: 75%."
Output: WARNING

Example 4:
Input: "Low disk space: 5% left."
Output: ERROR

Now classify:
Input: "CPU usage is 95%."
Output:
""",
]

for prompt in prompts:
    response = invoke_prompt(prompt, model="gpt-4o")
    print_llm_result(prompt, response)
