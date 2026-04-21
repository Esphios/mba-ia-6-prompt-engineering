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
Classify the log severity.

Input: "CPU usage is 95%."
Answer only with INFO, WARNING, or ERROR.
"""

msg2 = """
Classify the log severity.

Input: "CPU usage is 95%."
Think step by step about impact, evidence, and expected action.
At the end, give only the final answer after "Answer:".
"""

msg3 = """
Generate five independent classifications for this log.
Compare the final answers and choose the most consistent one.

Input: "CPU usage is 95%."
Answer only with INFO, WARNING, or ERROR.
"""

llm = ChatOpenAI(model="gpt-4o")

response1 = llm.invoke(msg1)
response2 = llm.invoke(msg2)
response3 = llm.invoke(msg3)

print_llm_result(msg1, response1)
print_llm_result(msg2, response2)
print_llm_result(msg3, response3)
