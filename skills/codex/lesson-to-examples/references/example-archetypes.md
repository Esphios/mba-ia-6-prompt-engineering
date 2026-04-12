# Example Archetypes

Use these archetypes when turning a lesson into runnable examples.

## Goal

Pick a script shape that matches the concept instead of forcing every example into the same weak pattern.

## Archetype 1: Baseline vs Improved Prompt

Best for:

- ambiguity reduction
- scope control
- output formatting
- prompt refinement

Shape:

1. Define one realistic task.
2. Run a weaker prompt.
3. Run a stronger prompt.
4. Print both prompts and both outputs.
5. Add a short comparison summary.

## Archetype 2: Mixed vs Separated Instructions

Best for:

- system vs user prompt
- global rules vs local task
- role separation

Shape:

1. Run one mixed prompt.
2. Run one split system/user version.
3. Compare behavior and output.

## Archetype 3: Template to Concrete Output

Best for:

- prompt structure template
- output contracts
- error handling
- assumptions and constraints

Shape:

1. Build a structured prompt with named sections.
2. Run it on a realistic input.
3. Print the prompt and the resulting structured output.

## Archetype 4: Zero-shot vs Few-shot

Best for:

- pattern teaching
- formatting consistency
- domain-specific classification

Shape:

1. Use the same task in zero-shot and few-shot forms.
2. Compare both outputs.
3. Highlight what the examples changed.

## Archetype 5: Trade-off Probe

Best for:

- cost, latency, quality
- simpler vs richer prompt choices
- scaling discussions

Shape:

1. Run two or three prompt variants.
2. Measure elapsed time and token usage if available.
3. Print the outputs and a compact comparison table.

## Archetype 6: Multi-step Chain

Best for:

- workflows
- staged prompt design
- decomposition of tasks

Shape:

1. Define separate prompt stages.
2. Feed each output into the next stage.
3. Save or print the final artifact.
4. Show the stage boundaries clearly.

## Selection Hint

If the lesson explains "why this prompt shape matters", prefer an archetype with direct comparison.

If the lesson explains "how this structure is built", prefer an archetype that produces a concrete artifact from a structured template.
