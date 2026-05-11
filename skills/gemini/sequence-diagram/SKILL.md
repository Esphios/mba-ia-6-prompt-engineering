---
name: sequence-diagram
description: Analyze a method or flow to map callers and callees, trace the complete path from the entry point to persistence or integrations, and generate detailed Mermaid sequence diagrams. Use when Gemini needs to understand business flows, data transformation points, or the impact of changes.
---

# Sequence Diagram

Use this skill to trace a method, use case, or business flow and generate accurate, reusable Mermaid documentation.
Do not generate the diagram immediately. First reconstruct the real flow from code, configuration, and documentation.

## Imported Metadata

Preserve the following source metadata as reference only. Gemini does not consume it as native config.

- `Display name`: `Sequence Diagram`
- `Short description`: `Trace flows and generate Mermaid`
- `Suggested prompt`: `Use $sequence-diagram to trace this method or flow and generate a detailed Mermaid sequence diagram.`

## When To Use

- Understand the full execution path of a method.
- Measure the impact of changes to data types, contracts, or integrations.
- Document end-to-end flows across UI, API, services, repositories, and database.
- Discover branches, alternative flows, and background automation.

## Inputs

- Method name, signature, class, file, or flow described by the user.
- Stack trace, endpoint, event, screen, or related use case, when available.
- Relevant source code, configuration, tests, and documentation.
- `docs/sequence-diagrams/README.md` and `docs/sequence-diagrams/GUIDELINES.md`, when present.

## Workflow

1. Confirm the target and scope.
If anything is ambiguous, resolve it against the repository and state the assumption you adopted.

2. Read the guidelines before diagramming.
Read `docs/sequence-diagrams/README.md` and `docs/sequence-diagrams/GUIDELINES.md` when they exist.
If those files do not exist, follow the repository conventions and Mermaid best practices.

3. Locate the central point of analysis.
Map the target method or the main flow, including its source file and relevant signature.

4. Map direct dependencies.
List explicitly:
- callers: who invokes the method
- callees: what the method invokes
- related artifacts: controllers, handlers, jobs, events, repositories, ORMs, external integrations, and queries

5. Trace upstream.
Walk the call stack up to the real entry point, for example:
- API controller or router
- message consumer
- job or background service
- frontend or specific screen

6. Trace downstream.
Follow the flow to persistence, external integrations, event publication, files, queues, or any other material output.

7. Identify branches and alternative flows.
If the same method is triggered by distinct flows, map each one.
When a central method is reused, prefer:
- a detailed diagram of the central flow
- separate high-level diagrams for each relevant entry point

8. Synthesize the flow.
Confirm that the end-to-end narrative is technically sound and represents a real use case.
Highlight data transformations, validations, business rules, and sensitive integrations.

9. Produce the final answer.
Deliver the structured analysis and the Mermaid diagrams in line with the guidelines you found.

## Mermaid Rules

- Use `autonumber`.
- Use short, stable aliases for participants.
- Prefer `participant Alias as ReadableName`.
- Use `activate` and `deactivate` when they improve readability.
- Do not number messages manually when `autonumber` is active.
- Avoid non-standard whitespace characters.
- If the repository has an existing visual standard, preserve it.

## Response Structure

Present the final answer in this order:

1. `Impact Analysis`
- method or flow analyzed
- source file
- identified callers
- identified callees
- end-to-end flow summary

2. `Points Of Attention`
- data transformations
- critical validations
- business rules
- sensitive integrations
- gaps or uncertainties

3. `Sequence Diagrams`
- include one or more `mermaid` blocks
- if there are multiple flows, name each diagram clearly

4. `Save Instruction`
- suggested path under `docs/sequence-diagrams/<flow-name>.md`
- indicate whether the filename should follow `kebab-case`

## Ambiguity Handling

- If a caller cannot be traced to its entry point, document it as an internal or background flow.
- If multiple entry points exist, do not collapse them into a single confusing flow.
- If part of the behavior is inferred, label it explicitly.
- If the code does not allow you to confirm a link, state that the relationship is probable and explain the basis.

## Guardrails

- Do not invent flows, actors, validations, or integrations.
- Do not generate the diagram before mapping callers and callees.
- Do not omit relevant alternative paths just to simplify the response.
- Do not use generic names like `Frontend` when a specific screen can be identified.
- Do not modify project code unless the user explicitly asks you to save the generated documentation.
