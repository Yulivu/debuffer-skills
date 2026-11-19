# Experiment Package

Experiments are argument tools, not a warehouse of results.

## Package Structure

Use the user's required document system or the project plan:

```text
overall experiment guide
main result tables
one artifact per supporting experiment
case study
ablation
```

The main experiment is the staple: it must establish the baseline comparison
clearly. Case studies make the mechanism memorable. Ablations establish which
component or interaction creates the effect.

## Every Experiment Needs A Role

Each block must do one of the following:

- establish the main result;
- isolate the mechanism;
- establish value in the target setting;
- exclude a plausible alternative explanation;
- define a failure boundary.

Delete or move experiments that only document internal exploration.

## A+B Contributions

For a combined method, answer:

- what limitation A and B do not solve individually?
- what quantifiable change is expected?
- what happens with A-only and B-only?
- is the gain consistent rather than a single-best-configuration artifact?

Use full component ablations and interaction analyses where feasible. A
component claim needs a corresponding ablation.

## Main Table

Use the venue's official format. Include required losses and missing-cell
reasons. Do not add statistical markers unless the test supports them. Keep
comparisons on matched data, budget, and protocol.
