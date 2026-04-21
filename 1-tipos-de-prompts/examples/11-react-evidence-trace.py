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

func createProduct(w http.ResponseWriter, r *http.Request) {
    var product Product
    json.NewDecoder(r.Body).Decode(&product)
    _, err := stmt.Exec(product.ID, product.Name, product.Price)
    if err != nil {
        http.Error(w, "internal server error", http.StatusInternalServerError)
        return
    }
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

llm = ChatOpenAI(model="gpt-4o")

response1 = llm.invoke(msg1)

print_llm_result(msg1, response1)
