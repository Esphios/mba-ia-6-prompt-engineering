from __future__ import annotations

import argparse
import json
from consensus import choose_answer, extract_answer

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*_args, **_kwargs) -> bool:
        return False

from common import (
    DEFAULT_TASK,
    SimpleResponse,
    build_llm,
    print_llm_result,
    resolve_message_text,
    resolve_text,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="CoT with self-consistency example.")
    parser.add_argument("--task", help="Task to solve.")
    parser.add_argument("--task-file", help="File containing the task.")
    parser.add_argument("--samples", type=int, default=3)
    parser.add_argument("--answer-label", default="Answer:")
    parser.add_argument("--model", default="gpt-4o")
    parser.add_argument("--temperature", type=float, default=0.7)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("--samples must be positive")
    if not args.answer_label or not args.answer_label.strip() or "\n" in args.answer_label or "\r" in args.answer_label:
        parser.error("--answer-label must be nonempty and single-line")
    return args


def main() -> None:
    args = parse_args()
    load_dotenv()

    task = resolve_text(args.task, args.task_file, DEFAULT_TASK)
    prompt = f"""
Solve the task below.
Generate one full reasoning path.
At the end, write the final answer after "{args.answer_label}".

Task:
{task}
"""

    llm = build_llm(args.model, args.temperature)
    samples: list[str] = []
    final_answers: list[str | None] = []
    for _ in range(args.samples):
        response = llm.invoke(prompt)
        content = resolve_message_text(response.content)
        samples.append(content)
        final_answers.append(extract_answer(content, args.answer_label))

    chosen_answer, counts = choose_answer(final_answers)

    content = (
        "SELF-CONSISTENCY RUN\n\n"
        + "\n\n".join(f"Sample {idx + 1}:\n{sample}" for idx, sample in enumerate(samples))
        + "\n\nSummary:\n"
        + json.dumps(
            {
                "answers": final_answers,
                "vote_counts": dict(counts),
                "chosen_answer": chosen_answer,
                "invalid_samples": sum(answer is None for answer in final_answers),
                "requested_samples": args.samples,
            },
            indent=2,
            ensure_ascii=True,
        )
    )
    print_llm_result(prompt, SimpleResponse(content))


if __name__ == "__main__":
    main()
