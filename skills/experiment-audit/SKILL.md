---
name: experiment-audit
description: Audit experiment code, data splits, ground truth, metrics, controls, and raw results for integrity and leakage. Use before accepting reported results as paper evidence.
---

# Experiment Audit

Check the experiment itself, not the prose.

## Required Checks

- Is the target metric computed from real ground truth or a labeled proxy?
- Can test data, labels, or selection information leak into training,
  hyperparameter tuning, or prompting?
- Are baselines run under matched data, budget, and evaluation settings?
- Are missing cells, failed runs, or exclusions disclosed?
- Do raw result files support every reported aggregate?
- Are seeds and variance handled according to the claim?

## Verdict

Return `PASS`, `WARN`, `FAIL`, or `BLOCKED`. A `PASS` requires complete
coverage of the audited scope. It does not establish that the method is novel or
that the paper is well written.

Do not edit experiment code during the audit. Produce a findings report with
file paths and evidence.
