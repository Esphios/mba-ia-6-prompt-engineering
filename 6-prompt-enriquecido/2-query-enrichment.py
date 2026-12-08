import json
from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, ConfigDict, Field
try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*_args, **_kwargs) -> bool:
        return False
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# ========= Configuration =========

@dataclass
class EnrichmentConfig:
    """Configuration for query enrichment"""
    model_name: str = "openai:gpt-4o-mini"
    temperature: float = 0.0
    max_rounds: int = 10

    # Define what information we want to collect
    required_information: Optional[List[Dict[str, str]]] = None

    def __post_init__(self):
        if self.required_information is None:
            # Default configuration for PR review scenario
            self.required_information = [
                {"field": "pr_id", "question": "What is the PR ID?"},
                {"field": "repository", "question": "What is the repository name?"},
                {"field": "branch", "question": "What is the branch name?"},
                {"field": "concerns", "question": "What are your specific concerns?"},
                {"field": "style_guide", "question": "What style guide should be followed?"},
                {"field": "test_requirements", "question": "What are the test requirements?"},
            ]

        if type(self.max_rounds) is not int or self.max_rounds < 1:
            raise ValueError("max_rounds must be a positive integer")
        fields = set()
        if not isinstance(self.required_information, list):
            raise ValueError("required_information must be a list")
        for item in self.required_information:
            if not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip() for k in ("field", "question")):
                raise ValueError("Each requirement needs a field and question")
            if item["field"] in fields:
                raise ValueError("Duplicate requirement field")
            fields.add(item["field"])


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


# ========= Models =========

class EnrichedQuery(BaseModel):
    """Structure for enriched query output"""
    model_config = ConfigDict(strict=True, extra="forbid")
    is_complex: bool = Field(description="Whether the query is complex")
    sub_queries: List[str] = Field(description="Breakdown into specific tasks")
    clarifications: List[str] = Field(description="Questions needing clarification")
    entities: List[str] = Field(description="Extracted entities")


# ========= Query Enricher =========

class QueryEnricher:
    """Handles query enrichment logic"""

    def __init__(self, config: EnrichmentConfig):
        self.config = config
        self.llm = init_chat_model(config.model_name, temperature=config.temperature)
        self.enrichment_chain = self._create_enrichment_chain()
        self.rewrite_chain = self._create_rewrite_chain()

    def _create_enrichment_chain(self):
        """Create the query enrichment chain"""

        # Build the list of required questions dynamically from config
        required_information = self.config.required_information or []
        questions_text = "\n".join([
            f'  * [{info["field"]}] {info["question"]}'
            for info in required_information
        ])

        enrichment_prompt = ChatPromptTemplate.from_messages([
            ("system", f"""You are a query refinement assistant for software development questions.

Your task is to identify missing information and generate clarifying questions.

Suggest clarifications for the configured requirements below; do not invent answers.

Output STRICT JSON with this structure:
{{{{
  "is_complex": bool,
  "sub_queries": [string],
  "clarifications": [string],
  "entities": [string]
}}}}

Rules:
- clarifications: generate contextual, natural questions for missing information.
  Prefix each configured-field question with its exact field ID in square brackets,
  for example "[repository] Which repository contains the PR?".
  Use these configured requirements:
{questions_text}
  Do not ask for secrets or unrelated fields. The application independently
  tracks explicit field confirmation and falls back to configured questions.
- sub_queries: Break down the request into specific tasks
- entities: Extract ONLY the information that was actually provided
- is_complex: true if multiple sub-tasks are needed

Return suggestions only; do not claim completion or authorization."""),
            ("user", "{question}")
        ])

        parser = StrOutputParser()
        return enrichment_prompt | self.llm | parser

    def _create_rewrite_chain(self):
        """Create chain to rewrite query in natural language"""
        rewrite_prompt = ChatPromptTemplate.from_messages([
            ("system", "Rewrite the information into a single, natural, well-formed question. Be concise and clear."),
            ("user", "Original request: {original}\n\nAdditional context:\n{context}")
        ])

        return rewrite_prompt | self.llm | StrOutputParser()

    def enrich(self, query: str) -> Dict[str, Any]:
        """Enrich a query with clarifications"""
        try:
            raw = self.enrichment_chain.invoke({"question": query})
            parsed = json.loads(raw, object_pairs_hook=unique_object)
            return EnrichedQuery.model_validate(parsed).model_dump()
        except Exception as exc:
            raise ValueError("Invalid enrichment response; no completion inferred") from exc

    def generate_natural_question(self, original: str, context: List[str]) -> str:
        """Generate natural language version of enriched query"""
        if not context:
            return original

        context_text = "\n".join([f"- {info}" for info in context])

        try:
            return self.rewrite_chain.invoke({
                "original": original,
                "context": context_text
            })
        except Exception as e:
            print("Could not generate rewrite; preserving original and confirmed context.")
            # Fallback: return concatenated version
            return f"{original} | " + " | ".join(context)


# ========= Interactive Session =========

class EnrichmentSession:
    """Manages interactive enrichment session"""

    def __init__(self, enricher: QueryEnricher):
        self.enricher = enricher
        self.initial_question = ""
        self.provided_information = []
        self.round_num = 0

    def _display_enrichment(self, enriched: Dict[str, Any]):
        """Display enrichment results"""
        print(f"\n=== Round {self.round_num}: Enrichment Output ===")
        print(json.dumps(enriched, indent=2, ensure_ascii=False))

    def _collect_answers(self, requirements: List[Dict[str, str]],
                         clarifications: List[str]) -> Dict[str, str]:
        """Use model-generated wording, but confirm only configured field IDs."""
        print("\nConfirm these fields, even if mentioned in the original request (Enter to skip):")
        answers = {}
        for requirement in requirements:
            field = requirement["field"]
            prefix = f"[{field}]"
            suggestions = [
                question[len(prefix):].strip()
                for question in clarifications
                if question.startswith(prefix) and question[len(prefix):].strip()
            ]
            # Ambiguous/missing suggestions cannot suppress required questions.
            question = suggestions[0] if len(suggestions) == 1 else requirement["question"]
            answer = input(f"  [{field}] {question}: ").strip()
            if answer:
                answers[field] = answer
        return answers

    def _show_progress(self, new_answers: List[str]):
        """Show progress of enrichment"""
        if new_answers:
            print(f"\n>>> Information provided in this round:")
            for answer in new_answers:
                print(f"    - {answer}")

    def run(self, initial_question: str) -> tuple[str, Dict[str, Any]]:
        """Run interactive enrichment session"""
        self.initial_question = initial_question
        self.provided_information = []
        self.round_num = 0

        print(f"\nInitial question: '{initial_question}'")
        print("="*60)

        requirements = self.enricher.config.required_information or []
        confirmed = {}
        enriched = self.enricher.enrich(initial_question)
        while self.round_num < self.enricher.config.max_rounds:
            self.round_num += 1
            self._display_enrichment(enriched)
            missing = [r for r in requirements if r["field"] not in confirmed]
            if not missing:
                break
            new_answers = self._collect_answers(missing, enriched.get('clarifications', []))
            if new_answers:
                confirmed.update(new_answers)
                self.provided_information = [f"{field}: {value}" for field, value in confirmed.items()]
                self._show_progress(self.provided_information)
                enriched = self.enricher.enrich(initial_question + " | " + " | ".join(self.provided_information))
            elif input("Continue with remaining clarifications? (yes/no): ").strip().lower() not in ('yes', 'y'):
                break

        missing_fields = [r["field"] for r in requirements if r["field"] not in confirmed]
        enriched = dict(enriched, confirmed_fields=confirmed, missing_fields=missing_fields,
                        status="partial" if missing_fields else "complete")
        print("\nConfigured field confirmation:", enriched["status"], "(not factual verification or authorization)")

        # Show final results
        print("\n=== Final Enriched Query (JSON) ===")
        print(json.dumps(enriched, indent=2, ensure_ascii=False))

        # Generate natural language version
        natural_question = self.enricher.generate_natural_question(
            self.initial_question,
            self.provided_information
        )

        print("\n=== Suggested Rewrite (verify against confirmed fields) ===")
        print(natural_question)

        return natural_question, enriched


# ========= Application =========

class QueryEnrichmentApp:
    """Main application class"""

    def __init__(self, config: Optional[EnrichmentConfig] = None):
        self.config = config or EnrichmentConfig()
        self.enricher = QueryEnricher(self.config)
        self.session = EnrichmentSession(self.enricher)

    def run_interactive(self):
        """Run interactive query enrichment"""
        print("Query Enrichment Technique")
        print("This technique transforms vague queries into detailed, specific questions")
        print("#"*60)

        try:
            print("\n" + "="*60)
            print("Interactive Query Enrichment")
            print("="*60)

            question = input("\nEnter your question (e.g., 'Review my PR'): ").strip()

            if question:
                final_question, enriched = self.session.run(question)
                return final_question, enriched
            else:
                print("No question provided.")
                return None, None

        except ValueError:
            print("Enrichment failed; no completed result.")
            return None, None
        except (EOFError, KeyboardInterrupt):
            print("\n\nProgram interrupted.")
            return None, None


# ========= Main Execution =========

if __name__ == "__main__":
    app = QueryEnrichmentApp()
    app.run_interactive()
