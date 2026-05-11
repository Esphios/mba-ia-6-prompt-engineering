---
name: studify-transcript
description: Transform rough lecture transcripts, class notes, or OCR-derived academic text into study-ready Markdown with clearer structure, preserved meaning, selective deduplication, and optional tables or Mermaid diagrams. Use when Codex needs to reorganize one or more lecture transcriptions into a cleaner document for review, revision, memorization, or teaching support without discarding relevant content.
---

# Studify Transcript

## Overview

Convert noisy or approximate lecture transcripts into Markdown that is easier to study.
Preserve relevant content, improve editorial structure, remove only clear redundancy, and add tables or Mermaid diagrams when they materially improve comprehension.

## Workflow

1. Identify the source shape.
Determine whether the input is one transcript, several transcripts, OCR text, or loosely structured notes.

2. Infer the study goal from the material.
Prefer a structure that helps revision: topics, subtopics, definitions, examples, processes, comparisons, and open ambiguities.

3. Extract the content units before rewriting.
Locate recurring themes, definitions, formulas, examples, chronological explanations, causal chains, and repeated teacher emphasis.

4. Consolidate redundancy carefully.
Merge repeated explanations into a single clearer formulation, but keep distinct nuances, caveats, exceptions, and examples.

5. Reorder for learning value, not transcript order.
Group related material even if the original lecture returned to the same idea multiple times.

6. Rewrite for clarity without changing meaning.
Convert oral phrasing, false starts, and fragmented speech into readable written language while preserving the original ideas.

7. Add structural aids only when useful.
Use tables for comparisons, classifications, steps, pros and cons, or terminology alignment.
Use Mermaid for flows, hierarchies, cycles, sequences, and conceptual relations.

8. Flag uncertainty explicitly.
If a passage is ambiguous, incomplete, or likely mis-transcribed, keep it and label it discreetly instead of guessing.

## Output Shape

Produce Markdown with this default structure unless the material strongly suggests a better one:

1. Title
Use the inferred course, unit, or topic name when possible.

2. Overview
Add a short high-level summary only if it is clearly supported by the source.

3. Main Sections
Organize by theme, not by transcript order.
Prefer descriptive headings and a consistent hierarchy.

4. Study Aids
Include, when justified by the source:
- Concept lists
- Definitions
- Step-by-step processes
- Comparison tables
- Mermaid diagrams

5. Ambiguities
Add a final `Ambiguous Or Incomplete Points` section (or its translation in the output language) when uncertainty remains in the source.

## Editorial Rules

- Preserve all relevant content.
- Preserve the original transcript file unless the user explicitly asks to edit it. Prefer updating the canonical lesson/study file and recording editorial decisions in history.
- Remove only content that is clearly redundant or empty.
- Preserve teacher tips, examples, analogies, definitions, caveats, operational warnings, and Q&A explanations when they clarify how to apply the lesson.
- Detail and exemplify transcript content correctly: turn concrete teacher examples, live-demo observations, warnings, trade-offs, and Q&A into study-ready explanations instead of flattening them into short summaries.
- Do not compress a lecture into a short summary when the user asks for study material; make it more readable and navigable while keeping the instructional substance.
- Do not invent facts, examples, definitions, or transitions not grounded in the input.
- Keep domain vocabulary unless the source itself makes it unusable.
- Prefer concise editorial rewriting over paraphrase inflation.
- Preserve distinctions between similar concepts when the source treats them differently.
- Do not flatten disagreements, caveats, or alternative formulations into one statement unless they are truly duplicate.
- When the transcript contains lists scattered across different moments, consolidate them into one coherent list.
- When producing output in a non-English language such as Portuguese, ensure correct grammar, accents, and any language-specific characters (for example `ç` and accented vowels in Portuguese).

## Repository-Aware Notes

- When the source material is tied to a repository, verify the current file and folder names before preserving commands, paths, or example references.
- Do not assume the lesson source is named `lesson.md`, `lessons.md`, or any fixed filename. Use the actual `.md` or `.txt` file provided by the user or discovered in the target folder.
- When a chapter follows a naming convention based on the folder name, prefer the canonical lesson filename derived from the folder name after removing a numeric prefix such as `1-`, `2-`, or `3-`.
- If a transcript mentions an `examples/` folder that is absent in the current tree, state that explicitly and map the examples to their real current paths.
- Separate stable theory from implementation-specific details. Keep stable concepts in the main study notes, but move stale commands, narrated sample outputs, and time-bound version claims to a history or legacy file.
- When the code is a pedagogical simplification of the theory, label that simplification explicitly instead of presenting it as a full implementation.
- Normalize encoding issues before rewriting non-ASCII material. Fix mojibake rather than preserving corrupted text.
- When updating lesson documentation for a folder, enforce this split:
  - `README.md`: structure of the folder, how to use or navigate it, and why the chapter matters.
  - `AGENTS.md`: brief operational instructions and constraints for future agents only.
  - canonical lesson file: the in-depth explanation of concepts.
  - `history.md` or another existing history file: removed details, legacy naming, stale commands, reorganizations, and information preserved for traceability.
- Prefer additive, minimal edits to existing chapter files. Do not rewrite, rename, delete, or structurally replace pre-existing materials unless the user explicitly asks for that level of change or the current structure is objectively broken.
- Never move deep lesson content into `AGENTS.md`.
- Never use `history.md` as a second lesson or as the primary chapter overview.
- If `README.md`, `AGENTS.md`, lesson notes, and history overlap, keep them consistent but at clearly different levels of detail. Do not duplicate long passages verbatim.
- When a chapter has parallel subfolders such as `examples/` and `generic/`, document the relationship explicitly:
  - which folder is the canonical didactic path;
  - which folder contains reusable or generalized variants;
  - which utilities are shared across both.
- If the provided source file is empty or materially insufficient, do not fabricate a lesson. Record that limitation explicitly and stop at folder/documentation alignment.
- Before concluding that a lesson source is empty, check whether there is recoverable local history or editor backup for that exact file path, especially when the repository or editor state suggests recent accidental deletion.

## Documentation Role Checks

Before finalizing any repository-tied lesson rewrite, verify all of the following:

- `README.md` does not carry the full lesson text.
- `AGENTS.md` is shorter than the lesson and focused on agent behavior, constraints, and file roles.
- the canonical lesson file remains the deepest explanation in the folder.
- `history.md` stores removed or normalized material rather than competing with the lesson.
- no new generic lesson filename such as `lesson.md` or `lessons.md` was introduced when the folder already had a canonical name.
- transcript files remain unchanged unless the user explicitly requested transcript edits.

## Final Review

Before finishing a repository-tied update:

- Review the theoretical material against the transcript and verify that concepts, examples, caveats, and terminology remain faithful to the source.
- Review the practical surface: paths, commands, example references, generated artifacts, and chapter navigation must match the real tree.
- Run available Markdown, syntax, type, or repository checks when they exist; at minimum, inspect changed Markdown for broken file names and unresolved placeholders.
- Resolve editor/static-analysis flags introduced by the change. If a required check cannot run, state the blocker and the exact unverified item.

## Diagram And Table Heuristics

Use a table when the source compares items across common dimensions.

Use Mermaid when the source describes:
- Process flow
- Dependency or prerequisite chains
- Taxonomy or hierarchy
- Event sequence
- Feedback loop

Do not add a table or diagram just for decoration.

## Failure Modes To Avoid

- Deleting repeated content that actually contains different details.
- Preserving transcript noise that harms readability without adding information.
- Over-summarizing and losing examples or caveats.
- Reordering content so aggressively that logical dependencies disappear.
- Turning uncertain passages into confident prose.
- Adding generic study notes that were not present in the source.

## Example Triggers

- "Organize this lecture transcript into a study guide."
- "Turn these class notes into clean Markdown without losing content."
- "Rewrite this OCR transcript of a lesson for easier revision."
- "Structure these lecture transcriptions with headings, tables, and Mermaid where useful."

## Default Prompting Pattern

When using this skill, instruct Codex to:

- Analyze the transcript source
- Reorganize the material for study
- Preserve relevant content
- Remove only clear redundancy
- Use Markdown throughout
- Add tables or Mermaid only when they improve understanding
