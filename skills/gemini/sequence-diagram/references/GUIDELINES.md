# Sequence Diagram Guidelines

This document defines standards for creating and maintaining diagrams under `docs/sequence-diagrams`.
The goal is to keep the diagrams clear, consistent, and useful for technical reading.

## File Naming

- Use `kebab-case`.
- Use the project's primary language.
- Choose a short, specific name for the flow being represented.

Examples:

- `order-processing.md`
- `user-registration.md`
- `daily-data-synchronization.md`

## Minimum File Structure

Each `.md` file should contain:

1. H1 title.
Suggested pattern: `# Sequence Diagram - <Flow Name>`

2. Short description.
Explain the purpose of the flow, the context, and the main actors.

3. One or more `mermaid` blocks.

## Mermaid Standard

### Theme

If the repository does not define another theme, use this initialization block:

```mermaid
%%{init: {'theme': 'base', 'themeVariables': { 'primaryColor': '#F4F4F4', 'primaryTextColor': '#333333', 'lineColor': '#546E7A', 'actorBkg': '#4285F4', 'actorTextColor': '#ffffff', 'participantBkg': '#4285F4', 'participantTextColor': '#ffffff'}}}%%
```

### Participants and Aliases

- Use `participant Alias as Readable Name`.
- The alias should be short, stable, and free of special characters.
- The readable name should be specific.
- For UI participants, prefer the actual screen name rather than generic labels like `Frontend`.

Examples:

```mermaid
participant Ctrl as OrderController
participant CheckoutView as View: CheckoutPage
participant DB as Database
```

Avoid:

- unnecessary quotes around the displayed name
- aliases with spaces or hyphens
- vague names when the real component can be identified

### Messages

- Use `autonumber`.
- Do not number messages manually.
- Be specific about the action, for example `POST /orders` or `SaveOrder(dto)`.

### Whitespace and Special Characters

- Do not use `&nbsp;` or other non-standard spaces.
- Avoid characters that could needlessly break the Mermaid parser.

### Activation

Use `activate` and `deactivate` when they make the flow clearer.

## Multiple Flows

When a central method is invoked by several use cases:

1. Create a detailed diagram of the central flow.
2. Create separate high-level diagrams for each relevant entry point.
3. If a flow cannot be traced back to its origin, document it as `Internal/Background Flow`.

No relevant flow should be omitted simply because its origin is less obvious.
