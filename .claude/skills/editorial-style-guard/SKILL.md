---
name: editorial-style-guard
description: Review and rewrite course documentation so conceptual explanations describe the topic directly instead of narrating provenance, instructor comments, transcript order, or content changes. Use when Codex edits Markdown course chapters, READMEs, AGENTS instructions, examples documentation, or study material in this repository and must keep historical/provenance notes only in appropriate metadata, transcript, or history files.
display_name: "Editorial Style Guard"
short_description: "Remove meta-narrative from course docs"
default_prompt: "Revise the course documentation so conceptual explanations describe the topic directly, while provenance and editorial history stay only in metadata or history files."
---

# Editorial Style Guard

Use this skill to keep course documentation focused on the current concept being taught.

## Core Rule

Write explanatory material in direct conceptual voice:

- Prefer: `Project State reduz risco porque documenta o sistema antes da modernização.`
- Avoid: `O professor reforça que Project State reduz risco.`

Prefer current-state descriptions:

- Prefer: `Os exemplos demonstram custo, ambiguidade e evidências.`
- Avoid: `Os exemplos foram adicionados para demonstrar custo, ambiguidade e evidências.`

## What To Preserve

Keep provenance and historical wording when it belongs to the file's job:

- `history.md`: editorial decisions, removed content, old names, restructuring notes, source provenance.
- Raw transcripts such as `Transcript-*.txt` or `Aula.html`: preserve original wording unless explicitly asked to normalize them.
- Structural metadata tables: source files and transcript files may be identified as sources or preserved artifacts.
- Operational AGENTS instructions: references to file roles are acceptable, but prefer `material principal` over `aula principal` when possible.

## What To Rewrite

Rewrite meta-narrative when it appears inside conceptual explanation:

- `o professor ressalta que...`
- `a aula mostra que...`
- `na aula foi explicado...`
- `o exemplo usado na aula...`
- `resultado comentado em aula...`
- `a transcrição menciona...`, when the point should be a concept or limitation.
- `foi adicionado`, `foi convertido`, `foi redesenhado`, `passou a...`, when the current version is what matters.
- `conteúdo retirado da ordem original`, when the current organization is the useful fact.

## Workflow

1. Read the nearest `AGENTS.md` files before editing.
2. Search the target scope with `rg` for likely meta-narrative:

```powershell
rg -n "professor|a aula|na aula|comentado em aula|transcri|foi adicionado|foram adicionados|foi convertido|foram convertidos|foi redesenhado|foram redesenhados|passou a|derivado|destacado" -g "*.md"
```

3. Exclude or treat carefully:
   - `history.md`
   - raw transcripts
   - generated outputs
   - skill documentation that intentionally describes transcript-processing behavior
4. For each match in study material or README content, decide whether it is:
   - provenance metadata, which can stay;
   - conceptual explanation, which should be rewritten;
   - operational instruction, which should be made file-role based.
5. Rewrite only the sentence or paragraph needed. Preserve meaning, examples, technical terms, paths, commands, and pt-BR.
6. Run a second `rg` pass on the edited scope. Remaining matches should be explainable as history, provenance metadata, raw source, or legitimate domain language.
7. Do not run code tests for documentation-only edits unless the change touches executable examples or commands.

## Rewrite Patterns

Use these transformations as defaults:

| Before | After |
| --- | --- |
| `O professor destaca que X.` | `X.` |
| `A aula mostra como X funciona.` | `X funciona assim:` |
| `Na demonstração, foi usado X.` | `Um exemplo é X.` |
| `Os exemplos foram adicionados para X.` | `Os exemplos demonstram X.` |
| `O conteúdo passou a usar X.` | `O material usa X.` |
| `Resultado comentado em aula:` | `Resultado observado:` |
| `Conceito da aula` | `Conceito` |

## Quality Bar

The final text should:

- describe concepts, workflows, examples, and limitations directly;
- avoid narrating who said it or when the file changed;
- keep history in `history.md`, not in the study flow;
- avoid hiding useful provenance where provenance is the purpose of the section;
- remain concise and natural in pt-BR.
