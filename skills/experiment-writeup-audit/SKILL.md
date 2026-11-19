---
name: experiment-writeup-audit
description: Audit whether the experiment section or plan is complete and convincing, including setting, baselines, metrics, coverage, controls, and claim alignment. Use before submission or when deciding whether more experiments are needed.
---

# Experiment Writeup Audit

Assess the experiment story and its coverage.

For every experiment block, verify:

- purpose and claim;
- dataset, split, and preprocessing;
- baselines and why they are sufficient;
- metric definition and aggregation;
- seeds and uncertainty;
- missing cells and failure reasons;
- ablation that isolates the contribution;
- matched controls for alternative explanations;
- mapping to the paper table or figure.

Pay special attention to A+B combinations. Require A-only, B-only, and
matched-control evidence before accepting a new mechanism claim.

Return a gap-ranked report. Do not add results or fabricate missing runs.
