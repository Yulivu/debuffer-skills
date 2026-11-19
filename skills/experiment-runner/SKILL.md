---
name: experiment-runner
description: Implement and run an approved academic experiment plan locally, monitor runs, collect raw outputs, and prepare a gated remote handoff. Use for experiment implementation, local smoke tests, monitoring, result collection, and research run provenance.
---

# Experiment Runner

Use the existing coding and data-analysis capabilities available in the host.
This skill owns only research-specific execution discipline.

## Before Running

Read the experiment plan and repository runbook. Confirm:

- exact config and suite;
- output directory under `experiments/runs/`;
- expected runtime and resource use;
- metric and failure criteria;
- approval status for expensive or remote work.

Run the smallest import, test, and smoke check first.

## Local Execution

- Keep reusable implementation in `src/` and thin entrypoints in `scripts/`.
- Write `metrics.json`, `summary.md`, `resolved_config.yaml`, and
  `run_metadata.json` for each run.
- Preserve seeds, command, commit, dirty status, environment, and raw logs.
- Do not copy pilot or smoke output into `experiments/results/`.
- Do not delete failed runs or overwrite prior artifacts.

## Remote Handoff

For AutoDL/HPC, dispatch `autodl-hpc`. Do not maintain separate Vast.ai, Modal,
or Qizhi skill wrappers. Use their official CLIs only if the user explicitly
requests one.

## Monitoring

Use the host's terminal, W&B, MLflow, or scheduler status. Detect NaN, missing
progress, failed jobs, and exhausted budget. Report machine facts. Do not
declare a scientific result good or sufficient.

## Completion

Summarize completed jobs, missing jobs, run paths, and the next allowed action.
Then dispatch `result-to-claim` and the relevant experiment audit before any
paper-level claim.
