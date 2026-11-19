---
name: experiment-plan
description: Convert an accepted research blueprint into a compact claim-driven experiment protocol with controls, baselines, ablations, pilot gates, compute budget, and run order. Use after research-blueprint or for explicitly exploratory planning.
---

# Experiment Plan

Build a question -> evidence -> run-order plan. Do not run experiments.

## Questions

Keep one primary question and at most one supporting question unless multiple
findings are inseparable. For each, define:

```text
claim
alternative explanation
minimum convincing evidence
falsification result
```

## Experiment Blocks

Include only:

1. anchor result;
2. mechanism isolation;
3. simplicity or overbuild control;
4. modern-component necessity when relevant;
5. failure analysis.

For a combined A+B method, include A-only, B-only, and matched-control evidence.
Do not claim a new mechanism when the result is only an untested module union.

## Run Order

Separate:

- sanity and metric validation;
- strongest baseline reproduction;
- pilot gate;
- main method;
- decisive ablations;
- robustness and appendix work.

The pilot gate must state reduced budget, expected signal, and
pass/fail/inconclusive rules. Pilot output is engineering evidence, not a paper
result.

## Output

Write `refine-logs/EXPERIMENT_PLAN.md` and
`refine-logs/EXPERIMENT_TRACKER.md`. Include config, output directory, seeds,
metrics, stopping rule, and compute estimate for every must-run block.
