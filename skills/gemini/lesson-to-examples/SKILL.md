---
name: Exemplify Lesson
description: Create chapter-aligned examples and supporting folder documentation from lesson notes, transcripts, or study markdown when a repository has lessons but lacks good examples, runnable demonstrations, or example-facing docs. Use when Gemini should turn a lesson file into concrete examples, README/AGENTS updates, and history notes while respecting the current folder structure and shared utilities.
---

# Exemplify Lesson

## Imported Metadata

Preserve the following source metadata as reference only. Gemini does not consume it as native config.

- `Display name`: `Exemplify Lesson`
- `Short description`: `Turn lesson notes into runnable examples`
- `Suggested prompt`: `Use Exemplify Lesson ($lesson-to-examples) to turn this lesson file into runnable examples for the chapter.`

## Overview

Use this skill to go from lesson material to examples that make the lesson easier to study and reuse.

This is the inverse of transcript-studying work: instead of turning examples into lessons, turn lessons into examples and example-facing documentation.

The skill is repository-aware. It should inspect the target chapter before creating anything, preserve the local conventions that already exist, and avoid inventing a structure that conflicts with the current tree.

Default to conservative edits. Preserve pre-existing scripts, docs, names, prompts, and runtime conventions unless the user explicitly asks for broader refactoring or the existing item prevents the example from working. Prefer additive improvements, small fixes, and focused alignment over wholesale rewrites.

## Workflow

1. Sanitize the lesson source first.
Extract the actual teaching goals, concepts, techniques, progression, and implementation cues from the lesson file before proposing any examples.

When the lesson source is a transcript, preserve the transcript unless the user explicitly asks to edit it. Use it to detail examples faithfully: teacher demos, warnings, comparisons, model/version observations, cost notes, tool traces, and caveats should inform examples or documentation without being invented or over-compressed.

2. Inspect the target chapter structure.
Read the current tree and identify:
- existing `README.md`, `AGENTS.md`, canonical lesson files, `history.md`, or any existing history file
- example folders such as `examples/` or `generic/`
- shared utilities such as `utils.py`, `common.py`, helper runners, or chapter-local conventions
- naming patterns, file casing, output artifacts, and current tech stack
- the actual lesson-source file in `.md` or `.txt` format
- whether the chapter uses a canonical filename derived from the folder name after removing a numeric prefix such as `3-`

3. Separate stable teaching intent from stale implementation detail.
Keep the lesson's core concepts, but do not blindly preserve outdated filenames, model names, commands, or integrations if the current chapter structure points elsewhere.

Before generating any example, positively verify that the source file contains real lesson content rather than placeholders, notes about missing content, or empty scaffolding.

Before treating the lesson source as empty or insufficient, check whether the content may still exist in local editor history or backup tied to that exact file path.

4. Brainstorm at least 3 materially different example portfolios before committing.
Use bounded Tree of Thought reasoning to compare distinct paths such as:
- minimal canonical examples
- classroom-first didactic progression
- reusable generic toolkit
- concept-plus-runner structure
- script-only versus mixed code and supporting docs

Read `references/example-portfolio-rubric.md` before selecting a direction.

5. Select the best portfolio.
Choose the strongest path based on:
- fidelity to the lesson
- alignment with the existing chapter structure
- implementation effort and maintainability
- pedagogical coverage
- reuse of existing utilities and conventions

Keep one strong alternative in mind in case the winning path depends on assumptions that fail during implementation.

6. Enrich the implementation framing before writing files.
For each example to be created, make the spec explicit:
- target concept
- role of the example in the chapter
- expected input and output
- degree of realism versus didactic simplification
- dependencies and shared utilities
- expected file names and placement

Before editing an existing example, decide whether the requested goal can be met by a minimal patch. Keep valuable existing prompts, scenarios, model calls, artifact generation, and comparisons unless they conflict with the lesson or fail validation.

Before locking the spec, read:

- `references/example-script-quality-checklist.md`
- `references/example-archetypes.md`

Prefer the smallest effective set of examples that still covers the lesson well.

7. Choose the example medium intentionally.
If the example can be expressed as a Python script that demonstrates the concept clearly, prefer a Python script.

Good candidates include:
- scripts that build prompts;
- scripts that compare prompt variants;
- scripts that simulate cost, latency, batching, or context strategies;
- scripts that print structured examples and explain what changed.

When the chapter is mostly conceptual and there is no runtime or code convention to inherit, standard-library Python scripts can be the safest default. Use markdown-only examples only when a script would be artificial or materially less useful.

If nearby chapters already use real prompt execution, prompt comparison, or output inspection with shared utilities, inherit that stronger pattern instead of falling back to static string-printing.

Prefer real LLM calls when the repository already has LangChain/OpenAI utilities or comparable runtime, nearby examples execute prompts, or the lesson is about prompting behavior, prompt structure, agent instructions, evaluation, output contracts, cost, latency, tokens, model differences, output variation, or reasoning.

8. Scope the portfolio.
Create at least 1 example per major topic cluster when practical.
Target 3 examples by default.
Use more when the lesson has clearly distinct topics, but keep the total between 3 and 8 examples.
If several topics are too similar, merge them into one stronger example instead of creating repetitive files.

9. Create or update the example files.
Generate examples that are:
- runnable or at least structurally executable within the chapter conventions
- clearly scoped to one concept or one step in a progression
- named consistently with neighboring files
- compatible with the chapter's existing utilities and imports
- materially useful for a student who runs them, not just reads them
- strong enough to show why the concept matters in practice

If you create Python examples, prefer:
- standard library only unless the chapter already has clear runtime conventions
- the chapter's real runtime conventions when they exist
- explanatory terminal output
- visible comparison between prompt variants when the concept is comparative
- actual prompt execution against the chapter's LLM stack when that is the established local style
- small, readable files
- one main idea per file

10. Test the examples.
After creating runnable examples, execute them when feasible and note the result.

For Python examples, run them directly unless the repository conventions require another entrypoint. If you could not test them, say so explicitly in the validation notes.

For LLM examples, if the chapter convention requires model calls, do not add a simulated non-credential path just for convenience unless the user asks for it. Verify imports, script structure, and static/type health even when credentials are unavailable. Run the model path when credentials are available and safe; otherwise state the missing credential, such as `OPENAI_API_KEY`.

11. Sync documentation while keeping responsibilities separate.
When the chapter structure uses docs, keep this split:
- `README.md`: structure of the folder, how to use it, how to run examples when applicable, and why the chapter matters
- `AGENTS.md`: brief instructions and constraints for future agents
- the canonical lesson file in `.md` or `.txt`: the in-depth study-oriented explanation
- `history.md` or another existing history file: removed, stale, renamed, or normalized details kept for traceability

Do not duplicate the same long text verbatim across all files.

Do not let `README.md` or `AGENTS.md` become substitutes for the lesson file.

Do not let `history.md` become a second lesson or a long README clone.

When examples are added or changed, update both:
- `README.md`, so the folder overview actually points readers to the examples
- the lesson file itself, so the study material references the example files where they help understanding

12. Preserve removals in history.
If you remove or normalize outdated filenames, commands, paths, generated outputs, or implementation claims, record the rationale in the chapter history file instead of dropping them silently.

13. Validate the result.
After editing:
- check that file names and commands match the current tree
- verify the examples fit the chapter's real structure
- verify docs point to the right files
- verify the lesson references the examples meaningfully
- verify the examples are demonstrative, not just static prompt text with `print()`
- review theory against the lesson/transcript so concepts, examples, caveats, and terminology are accurate
- review practice against the runnable surface so imports, commands, artifacts, paths, and environment requirements are correct
- resolve editor/static-analysis flags introduced by the change, including type errors from LLM response wrappers or broad structured dictionaries
- note any parts you could not execute or validate

## Output Contract

Return:

1. `Lesson source`
   - which file or files were used
2. `Chapter scan`
   - current structure, conventions, and shared utilities
3. `Example portfolio options`
   - at least 3 materially different paths, summarized compactly
4. `Chosen portfolio`
   - winner and why it won
5. `Planned examples`
   - which files will be created or updated
6. `Documentation sync`
   - what happened to `README.md`, `AGENTS.md`, lesson docs, and history
7. `Validation notes`
   - what was checked and what remains unverified

## Guardrails

- Never generate examples from the lesson text alone without inspecting the current folder.
- Never assume `examples/`, `generic/`, `README.md`, or `AGENTS.md` exist; verify first.
- Never assume the study file is called `lesson.md` or `lessons.md`; support any concrete `.md` or `.txt` lesson-source file.
- Do not invent helper files or folder structures if the current chapter already has a clear convention.
- Do not present pedagogical simplifications as full production implementations.
- If the lesson source is empty or materially insufficient, do not invent examples. Create or update the folder documentation to reflect the missing source, record the limitation in history, and stop before fabricating lesson content.
- If the chapter uses the folder name as the canonical lesson filename after removing a numeric prefix, preserve that convention and avoid creating a competing generic file such as `lesson.md`.
- Do not remove stale data silently; move it to a history file when the chapter has one or create one if needed.
- Do not make aggressive rewrites to pre-existing examples, prompts, utilities, or docs unless the user explicitly asks for refactoring or the existing implementation is blocking correctness.
- Do not overwrite the lesson with the examples. Keep lesson-facing and example-facing artifacts separate.
- Prefer updating an existing documentation split over introducing a new, conflicting split.
- Do not produce more than 8 examples for one chapter unless the user explicitly asks for broader coverage.
- Never treat `AGENTS.md` as the place for deep conceptual explanation.
- Never treat `README.md` as the place for full historical notes or archival context.
- Do not default to examples that only print hard-coded prompts if the chapter can support stronger runnable comparisons.
- Do not call an example "executable" if it merely echoes strings without demonstrating the concept.
- If you update chapter docs, verify that:
  - `README.md` explains structure and usage;
  - `AGENTS.md` stays brief and agent-oriented;
  - the canonical lesson file remains the deepest explanation;
  - `history.md` keeps removed or old details instead of the main docs carrying them.

## Reference

Read `references/example-portfolio-rubric.md` when choosing between candidate example sets or deciding how much of the lesson should become code versus documentation.

Use `references/example-script-quality-checklist.md` to decide whether an example is actually strong enough.

Use `references/example-archetypes.md` to choose a script shape that matches the lesson concept.
