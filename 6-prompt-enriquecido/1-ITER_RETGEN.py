try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*_args, **_kwargs) -> bool:
        return False
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

llm = init_chat_model("openai:gpt-4o-mini", temperature=0.7)

# ========= Enhanced Prompt Templates =========

# Prompt to generate initial draft with MANY specific gaps
draft_prompt = PromptTemplate(
    input_variables=["question"],
    template=(
        "You are an expert assistant with limited initial knowledge.\n"
        "Answer the following question, but you MUST mark MANY specific details as missing.\n"
        "Use [MISSING: ...] markers for:\n"
        "- Specific version numbers and release dates\n"
        "- Technical specifications and parameters\n"
        "- Performance metrics and benchmarks\n"
        "- Comparison data between different versions\n"
        "- Implementation details and code examples\n"
        "- Real-world use cases and case studies\n"
        "- Limitations and known issues\n"
        "- Future roadmap and upcoming features\n\n"
        "Be thorough in identifying what specific information would make the answer complete.\n"
        "Start with a basic overview but mark MANY specific details as missing.\n\n"
        "Do not generate more than 5 MISSING Markers.\n"
        "Question: {question}\n\n"
        "Answer:"
    ),
)

# Prompt to generate queries from gaps - now more specific
query_prompt = PromptTemplate(
    input_variables=["draft"],
    template=(
        "You received the following draft with gaps:\n{draft}\n\n"
        "For each [MISSING: ...] marker, provide information to fill that gap.\n"
        "Format each as: 'For [MISSING: topic]: provide an explicitly unverified suggestion or mark unknown'\n"
        "Do not invent facts, dates or versions; no external retrieval is available.\n"
        "Example: 'For [MISSING: version numbers]: requires an authoritative source'\n"
        "List information for each gap, maximum 5 items."
    ),
)

# Prompt to fill gaps gradually based on complexity
fill_prompt = PromptTemplate(
    input_variables=["question", "draft", "queries", "iteration"],
    template=(
        "Original question: {question}\n\n"
        "Current draft (iteration {iteration}):\n{draft}\n\n"
        "Information to help fill the gaps:\n{queries}\n\n"
        "CRITICAL INSTRUCTIONS:\n"
        "1. Replace a marker only when sufficient evidence is available; otherwise retain it\n"
        "2. When evidence supports a replacement, replace the marker with the supported content\n"
        "3. Treat model-generated suggestions above as unverified, not as evidence\n"
        "4. Do NOT add any new [MISSING:] markers - only fill or keep existing ones\n"
        "5. If you cannot fill a gap with certainty, keep it as [MISSING: ...]\n\n"
        "Example of preserving uncertainty:\n"
        "- Do not remove a marker merely to reduce its count.\n"
        "- Keep [MISSING: version numbers and release dates] without a reliable source.\n\n"
        "Important: This is iteration {iteration}. Do not force progress or fabricate evidence.\n\n"
        "Rewrite the ENTIRE answer, retaining unresolved markers:"
    ),
)

# New prompt to identify additional gaps after filling
expansion_prompt = PromptTemplate(
    input_variables=["draft"],
    template=(
        "Review this draft answer:\n{draft}\n\n"
        "Identify areas that could benefit from MORE specific information.\n"
        "Add new [MISSING: ...] markers for:\n"
        "- Technical details that were glossed over\n"
        "- Specific examples that would clarify concepts\n"
        "- Comparative data that would add context\n"
        "- Implementation specifics that developers would need\n\n"
        "Return the same text but with ADDITIONAL [MISSING: ...] markers for deeper details:"
    ),
)

# ========= Create Runnable Chains =========

draft_chain = draft_prompt | llm | StrOutputParser()
query_chain = query_prompt | llm | StrOutputParser()
fill_chain = fill_prompt | llm | StrOutputParser()
expansion_chain = expansion_prompt | llm | StrOutputParser()

# ========= Enhanced Main Function =========

def iter_retgen_multi(question: str, max_iters: int = 10, target_completeness: float = 0.95):
    """
    Demonstrate bounded iterative draft refinement without external retrieval.
    Marker counts do not measure factual accuracy or semantic completeness.

    Args:
        question: The question to answer
        max_iters: Maximum number of iterations to refine the answer
        target_completeness: Legacy compatibility argument; unused, not a completeness threshold

    Returns:
        The unverified refined draft
    """

    if type(max_iters) is not int or max_iters < 1:
        raise ValueError("max_iters must be a positive integer")

    # Generate initial draft with many gaps
    draft = draft_chain.invoke({"question": question})
    print("\n=== Initial Draft (with many gaps) ===")
    print(draft)

    # Count initial gaps
    initial_gaps = draft.count("[MISSING:")
    print(f"\n Initial gaps identified: {initial_gaps}")

    actual_iterations = 0
    consecutive_no_progress = 0

    # Iterative refinement - continue until complete or max iterations
    for iteration in range(max_iters):
        actual_iterations = iteration + 1
        current_gaps = draft.count("[MISSING:")

        # Check if we've reached completion
        if current_gaps == 0:
            print("\n No explicit gap markers remain; factual accuracy unverified.")

            # Only expand in early iterations, not indefinitely
            if iteration < 2:  # Only expand in first couple iterations
                print("Checking for areas to expand...")
                draft = expansion_chain.invoke({"draft": draft})
                current_gaps = draft.count("[MISSING:")

                if current_gaps == 0:
                    print(" No new gap markers; completeness and accuracy unverified.")
                    break
                else:
                    print(f" Identified {current_gaps} new areas for expansion")
                    consecutive_no_progress = 0  # Reset counter
            else:
                print("Stopping with no explicit gap markers; factual accuracy unverified.")
                break  # Stop after filling all gaps in later iterations

        print(f"\n{'='*60}")
        print(f" ITERATION {iteration + 1}")
        print(f" Current gaps to address: {current_gaps}")
        print('='*60)

        # Generate unverified suggestions for missing information
        queries = query_chain.invoke({"draft": draft})
        print("\n=== Unverified Model Suggestions ===")
        queries_list = queries.split('\n')
        for i, query in enumerate(queries_list[:10], 1):  # Show max 10 queries
            if query.strip():
                print(f"{i}. {query.strip()}")
        if len(queries_list) > 10:
            print(f"   ... and {len(queries_list) - 10} more queries")

        # Fill gaps with new information (gradual filling based on iteration)
        draft = fill_chain.invoke({
            "question": question,
            "draft": draft,
            "queries": queries,
            "iteration": iteration + 1
        })

        # Show refined answer
        print("\n=== Refined Answer ===")
        print(draft[:500] + "..." if len(draft) > 500 else draft)  # Show preview

        # Report progress
        new_gaps = draft.count("[MISSING:")
        filled = current_gaps - new_gaps
        print(f"\nProgress: Filled {filled} gaps, {new_gaps} remaining")

        # Check if we're making progress
        if filled <= 0:
            consecutive_no_progress += 1
            if consecutive_no_progress >= 3:
                print("\nNo progress in 3 consecutive iterations. Stopping.")
                break
        else:
            consecutive_no_progress = 0

    print(f"\n{'='*60}")
    print(f" REFINEMENT STOPPED after {actual_iterations} iterations")
    print(f"{'='*60}")

    return draft


# ========= Main Execution =========

if __name__ == "__main__":
    # Using a complex technical question that naturally requires multiple iterations
    demonstration_question = (
        "Explain about the LangChain and LangGraph"
    )

    print(f"'{demonstration_question}'")
    print("#"*60)

    # Run with more iterations to ensure completion
    final_answer = iter_retgen_multi(demonstration_question, max_iters=10)

    print("\n" + "="*60)
    print("FINAL UNVERIFIED DRAFT:")
    print("="*60)
    print(final_answer)

    # Final statistics
    final_gaps = final_answer.count("[MISSING:")
    initial_length = len(demonstration_question)
    final_length = len(final_answer)

    print("\n" + "="*60)
    print(f"FINAL STATISTICS:")
    print(f"   - Remaining gaps: {final_gaps}")
    print(f"   - Draft/question character ratio: {final_length / initial_length:.1f}x original question length")
    print("="*60)
