---
name: refactor-partial-class-csharp
description: C# class refactoring specialist. Use this skill when the user needs to split a large C# file into partial classes, grouping members by domain, function, or dependency, without changing the existing logic.
---

# Refactor Partial Class CSharp

Use this skill to split a large C# class into more cohesive `partial` files without changing the logic.
The focus is organization, readability, and maintenance. The behavior must remain the same.

## Imported Metadata

Preserve the following source metadata as reference only. Gemini does not consume it as native config.

- `Display name`: `Refactor Partial Class CSharp`
- `Short description`: `Split C# classes into partials`
- `Suggested prompt`: `Use $refactor-partial-class-csharp to split this large C# class into partial files without changing the logic.`

## When To Use

- When a C# class has grown too large and concentrates too many responsibilities.
- When the class should be organized by domain, type of operation, or dependency.
- When the goal is to improve navigation and maintenance without redesigning the architecture.

## Inputs

- Path to the `.cs` file.
- Class name, when the file alone is not clear.
- Raw class content, when the user does not provide a path.
- Additional user constraints, such as file naming, target folder, or areas that must not be touched.

If there is no path, class name, or sufficient content, ask for the correct location before proceeding.

## Grouping Order

When deciding how to split the class, follow this priority:

1. Business domain.
Examples: `User`, `Product`, `Order`, `Authorization`, `Reports`.

2. Technical function.
Examples: `Queries`, `Commands`, `Downloads`, `Integrations`, `Validation`.

3. Dependency affinity.
Group members that use the same services, repositories, gateways, or helpers.

## Workflow

1. Resolve the target class.
Find the main file, the namespace, the class declaration, and any related files.

2. Inventory the members.
Map methods, properties, events, nested types, fields, constructors, comments, attributes, and `#region` markers.

3. Map dependencies and affinities.
Identify which fields, services, repositories, utilities, and shared types each member uses.

4. Build the split plan.
Group the members by the priority order defined above.
Review the plan to avoid artificial files or meaningless categories.

5. Define the anchor file.
Unless instructed otherwise, keep the following in the main file:
- main class declaration
- constructor
- private fields and `private readonly` fields
- constants and shared structural behavior

6. Create the partial files.
Use deterministic names such as `ClassName.<Category>.cs`.
All files must keep the same namespace and the same class with the `partial` keyword.

7. Preserve the logic.
Do not change the internal implementation of methods, except for mechanical adjustments strictly required by the split.

8. Validate.
If you can compile or run focused tests, validate the refactoring.
If validation is not possible, state the verification gap.

## Technical Rules

- Preserve access modifiers, names, parameters, and return types.
- Preserve attributes, comments, XML docs, and `#region` markers when meaningful.
- Keep only the `using` directives that each partial file actually needs.
- Do not move automatically generated code into manual files without a reason.
- Do not rename existing methods, properties, fields, or files unless the user asks.
- Do not create new abstractions, interfaces, or classes outside the scope of the `partial` split.

## Response Structure

When the refactoring is presented in a response, use this structure:

1. `Split Plan`
- analyzed file or class
- main grouping criterion
- categories created

2. `Files Generated or Changed`
- list each partial file
- explain in one line what was moved into it

3. `Code`
- show only what is needed for the user to understand the split
- if the change was applied in the repository, prefer a clear summary of the changes

4. `Validation`
- builds, tests, or checks executed
- remaining gaps

## Guardrails

- Do not change business logic.
- Do not change public contracts without explicit instruction.
- Do not scatter shared fields across multiple files without a clear criterion.
- Do not create too many partial files for trivial categories.
- Do not discard existing comments.
