# Example Portfolio Rubric

Use this reference when deciding what kind of example set should be created from a lesson file.

## Goal

Choose the example portfolio that best translates the lesson into runnable or near-runnable artifacts without breaking the current chapter structure.

The winner is not the portfolio with the most files.
The winner is the one with the best balance of lesson fidelity, structural fit, maintainability, and teaching value.

## Default Portfolio Types

At depth 1, try to surface materially different portfolio shapes such as:

1. Minimal canonical set
- a small number of examples, each mapped to one major concept
- best when the chapter is early-stage or sparse

2. Didactic progression set
- examples ordered like the lesson narrative, from simpler to more complex
- best when the chapter is teaching-first

3. Reusable toolkit set
- examples plus runners/helpers with stronger reuse
- best when the chapter is also meant to be used outside the classroom flow

4. Hybrid set
- one didactic track plus one reusable layer such as `generic/`
- best when the repository already supports parallel tracks

## Weighted Rubric

Score each candidate on a 1 to 10 scale.

| Dimension | Weight | What it measures |
| --- | ---: | --- |
| Lesson fidelity | 0.25 | How well the examples cover the real teaching goals |
| Structural fit | 0.20 | How well the portfolio matches the current folder conventions |
| Pedagogical clarity | 0.20 | How easy it is to understand and teach from the resulting examples |
| Maintainability | 0.15 | How easy the example set will be to keep aligned later |
| Reuse leverage | 0.10 | Whether the resulting files help beyond one lesson read |
| Validation readiness | 0.10 | How feasible it is to check names, commands, and relationships afterward |

## Tie-Breaking

If two portfolios are close, prefer the one that:

1. reuses existing utilities and naming patterns
2. requires fewer speculative assumptions
3. is easier to document clearly
4. can be extended later without rework

## Failure Modes

- creating examples that merely restate the lesson instead of demonstrating it
- forcing a new folder structure when the chapter already has one
- overproducing examples for minor concepts
- ignoring existing shared utilities
- documenting the portfolio as if all examples already existed before verification
