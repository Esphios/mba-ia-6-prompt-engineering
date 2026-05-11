try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*_args, **_kwargs) -> bool:
        return False

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate


load_dotenv()

llm = init_chat_model("openai:gpt-4o-mini", temperature=0)
parser = StrOutputParser()

query = "Como cachear prompt em aplicações com IA?"

query2doc_prompt = PromptTemplate(
    input_variables=["query"],
    template=(
        "Você prepara texto auxiliar para busca léxica BM25/Elastic.\n"
        "Gere um mini-documento neutro, factual e curto para expandir vocabulário.\n"
        "Não responda como tutorial completo e não invente produto específico.\n\n"
        "Consulta original: {query}\n\n"
        "Mini-documento:"
    ),
)

hyde_prompt = PromptTemplate(
    input_variables=["query"],
    template=(
        "Você prepara documento hipotético para busca semântica por embeddings.\n"
        "Gere uma resposta plausível, como se fosse um trecho de documento ideal.\n"
        "O texto será usado para recuperar fontes reais depois, não como resposta final.\n\n"
        "Consulta original: {query}\n\n"
        "Documento hipotético:"
    ),
)


def preview(title: str, text: str) -> None:
    print()
    print("=" * len(title))
    print(title)
    print("=" * len(title))
    print(text.strip())


def main() -> None:
    print(f"Consulta original: {query}")

    query2doc_chain = query2doc_prompt | llm | parser
    hyde_chain = hyde_prompt | llm | parser

    try:
        query2doc = query2doc_chain.invoke({"query": query})
        hyde = hyde_chain.invoke({"query": query})
    except Exception as exc:
        print(f"Chamada ao LLM falhou: {type(exc).__name__}: {exc}")
        return

    preview("Query2Doc: texto auxiliar neutro", query2doc)
    preview("HyDE: documento hipotético", hyde)

    print()
    print("Uso esperado:")
    print("- Query2Doc: concatenar com a consulta para busca léxica.")
    print("- HyDE: gerar embedding do documento hipotético e recuperar fontes reais.")


if __name__ == "__main__":
    main()
