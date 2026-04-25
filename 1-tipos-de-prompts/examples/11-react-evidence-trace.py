import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompt = """
You are a Go backend engineer helping debug a REST API.
Use the ReAct style reasoning: alternate between "Thought:", "Action:" and "Observation:".
At the end, conclude with "Final Answer:" as your recommended fix.

Do not fabricate information that is not provided in the context.

Context: A user reports that the endpoint `POST /products` always returns HTTP 500.

Evidence 1 - handler:
```go
type Product struct {
    ID    string `json:"id"`
    Name  string `json:"name"`
    Price string `json:"price"`
}
```

Evidence 2 - database schema:
```sql
products.id UUID PRIMARY KEY
products.name TEXT NOT NULL
products.price NUMERIC(10,2) NOT NULL
```

Evidence 3 - log:
pq: invalid input syntax for type numeric: "R$ 19,90"
"""

response = invoke_prompt(prompt, model="gpt-4o")
print_llm_result(prompt, response)
