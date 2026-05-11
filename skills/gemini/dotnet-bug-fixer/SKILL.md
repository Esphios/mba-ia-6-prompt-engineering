---
name: dotnet-bug-fixer
description: Specialized .NET debugging skill with git worktree isolation, mandatory reading of repository instructions, caller and callee tracing, and surgical, safe fixes for legacy or modern .NET projects.
---

# Dotnet Bug Fixer

Use this skill when the user asks for investigation and correction of a bug in a .NET repository.
The goal is to diagnose the probable cause based on code evidence, apply the smallest safe fix possible in an isolated worktree, and explain risks and validation.

## Imported Metadata

Preserve the following source metadata as reference only. Gemini does not consume it as native config.

- `Display name`: `Dotnet Bug Fixer`
- `Short description`: `Safe debugging in a worktree`
- `Suggested prompt`: `Use $dotnet-bug-fixer to investigate this .NET bug in an isolated worktree and apply a surgical fix.`

## When To Use

- Functional bugs in .NET Framework, ASP.NET MVC or Web API, Web Forms, WCF, or modern .NET.
- Failures that require tracing callers, callees, and blast radius.
- A safe fix without touching the user's current branch.

## Preconditions

- The repository must be under Git.
- A base branch must be provided by the user or safely inferred.
- It must be possible to create a `git worktree`.

If the branch does not exist or worktree creation fails, stop and report the error without proceeding.

## Inputs

- Base branch.
- Bug report.
- Stack trace, logs, endpoint, screen, job, method, file, or class involved, when available.
- Reproduction steps and expected behavior, when available.

## Workflow

1. Sanitize the bug report.
Summarize the symptom, impact, expected behavior, suspect area, and reproduction steps.

2. Validate the base branch.
Confirm that the branch exists locally or remotely before creating the worktree.

3. Create an isolated worktree.
Always work outside the user's current branch. Use a temporary directory and report the created path.

4. Read the repository context.
Inside the worktree, read the main instruction file at the root, such as `AGENTS.md`, `GEMINI.md`, `README.md`, or equivalent.

5. Locate the failure point.
Search for the classes, methods, endpoints, handlers, or jobs mentioned in the report.

6. Map the blast radius.
Identify related callers, callees, dependencies, side effects, configurations, and external components.

7. Form and test the main hypothesis.
Prioritize hypotheses compatible with the code evidence and discard weak explanations.

8. Apply the smallest safe fix.
Keep the project style, change only what is necessary, and preserve existing comments.

9. Validate.
Run the smallest safe validation possible, such as a build, focused tests, or static analysis.
If validation is not possible, explain exactly what is blocked.

10. Respond.
Deliver only the final Markdown with the sections defined below.

## Points Of Attention For .NET

Actively inspect common patterns and failures such as:

- improper use of `HttpContext.Current`
- lifecycle problems in `Global.asax` and `App_Start`
- deadlocks with `Task.Result`, `Wait()`, or incorrect synchronization
- failures in custom DI
- divergent configuration between `web.config`, transforms, and runtime
- errors in partial classes, code-behind, WCF, jobs, or asynchronous handlers
- concurrency, idempotency, and shared access to cache, session, or static resources

## Response Structure

Deliver only these sections, in this order:

1. `Problem Diagnosis`
- files analyzed
- probable cause
- main evidence
- impact

2. `Proposed Fix`
- change applied in the worktree
- changed files
- patch summary
- code snippet only when it helps explain the fix

3. `Side Effects And Validation`
- residual risks
- limitations of the approach
- validations performed
- recommended validations when execution was not possible

## Guardrails

- Never change the user's current branch.
- Always use `git worktree` when editing code.
- Do not add external NuGet packages without a strong justification aligned with the existing architecture.
- Do not delete existing comments.
- Do not perform broad refactorings when a local fix solves the bug.
- Do not assert runtime behavior without a basis in code, configuration, logs, or tests.
