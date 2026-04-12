# Example Script Quality Checklist

Use this checklist before accepting a generated example set.

## Goal

Prevent weak examples that only restate the lesson or print static prompt text.

The default quality bar should be closer to a runnable demonstration than to a note disguised as code.

## Minimum Bar

An example script should usually satisfy most of these:

1. It demonstrates one concept clearly.
2. It makes the concept observable in the output.
3. It uses realistic task input rather than placeholder-only text.
4. It helps a student understand why the technique matters.
5. It is runnable within the chapter's actual conventions.

## Strong Signals

Prefer examples with signals like:

- same task, different prompt variants
- baseline versus improved prompt
- explicit comparison between outputs
- visible artifact generation
- token or latency comparison when the lesson discusses trade-offs
- realistic system and user message separation
- constrained output format that can be inspected

## Weak Signals

Treat these as warning signs:

- the script only prints a hard-coded prompt and a short commentary
- the output never changes because no actual model call or useful simulation occurs
- the script teaches the lesson only through comments, not through behavior
- the example is so abstract that the student cannot tell what improved
- multiple scripts repeat the same pattern with different strings

## Fit Rules

- If neighboring chapters use real LLM calls, prefer real LLM calls.
- If a shared utility already exists for displaying prompts and responses, reuse it or create a chapter-local equivalent with similar clarity.
- If a concept is about trade-offs, include measurable evidence or an explicit comparison table in the output.
- If a concept is about structure, show both the weaker and stronger structure on the same task.

## Acceptance Question

Before finalizing, ask:

> If a student runs this file, will they learn something materially clearer than they would from reading the lesson paragraph alone?

If the answer is "not really", the example needs another iteration.
