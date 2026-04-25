import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PARENT_DIR = CURRENT_DIR.parent
if str(PARENT_DIR) not in sys.path:
    sys.path.append(str(PARENT_DIR))

from utils import invoke_prompt, print_llm_result


prompts = [
    """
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
""",
    """
You are a travel planner helping a family choose transport from Orlando to New York.
Use ReAct: alternate between "Thought:", "Action:" and "Observation:".
At the end, conclude with "Final Answer:".

Context:
- 2 adults and 2 children.
- Budget: max $1,000 for transport.
- Flight: $220 per person round trip, 3 hours, plus $80 total in baggage fees.
- Train: $150 per person round trip, 20 hours, beds available for $50 per person.
- Car rental: $60/day, 2 driving days each way, gas and tolls estimated at $250.
- They must arrive rested for a wedding the next morning.
""",
]

for prompt in prompts:
    response = invoke_prompt(prompt, model="gpt-4o")
    print_llm_result(prompt, response)
