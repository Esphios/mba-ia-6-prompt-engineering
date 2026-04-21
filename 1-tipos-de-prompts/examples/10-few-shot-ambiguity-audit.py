import sys
from pathlib import Path

from langchain_openai import ChatOpenAI
try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*_args, **_kwargs) -> bool:
        return False

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import print_llm_result

load_dotenv()

msg1 = """
Example:
Input: "Database connection lost at 10:34."
Output: ERROR

Now classify:
Input: "CPU usage is 95%."
Output:
"""

msg2 = """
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
"""

msg3 = """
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
"""

llm = ChatOpenAI(model="gpt-4o")

response1 = llm.invoke(msg1)
response2 = llm.invoke(msg2)
response3 = llm.invoke(msg3)

print_llm_result(msg1, response1)
print_llm_result(msg2, response2)
print_llm_result(msg3, response3)
