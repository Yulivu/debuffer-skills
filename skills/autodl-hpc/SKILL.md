---
name: autodl-hpc
description: Prepare and gate academic GPU experiments on AutoDL or another SSH/HPC host with local smoke checks, preflight, approved formal runs, result transfer, and verified shutdown. Use only for remote heavy-compute operations.
---

# AutoDL And HPC

Remote execution is opt-in. Default to command preparation and user approval.

## Boundary

- Do not store passwords or private keys in the repository.
- Use the provider-issued SSH command or the user's configured host profile.
- Do not upload the whole repository or `.git/`.
- Do not kill other users' processes.
- Do not start a formal suite before smoke and pilot gates pass.

## Sequence

1. Local tests and tiny smoke.
2. Remote environment preflight.
3. Data availability and checksum verification.
4. Smoke suite.
5. Pilot with bounded budget.
6. Explicit approval naming the formal suite and output directory.
7. Formal suite run.
8. Result transfer and local audit.
9. Shutdown only after approval, then verify SSH is unreachable.

## Artifacts

- `docs/runbooks/AUTODL_HPC_RUNBOOK.md`
- `experiments/suites/autodl_smoke.yaml`
- `experiments/runs/preflight/`
- `experiments/runs/autodl_smoke/`
- `experiments/runs/pilot/`
- `experiments/runs/<formal-suite>/`

Use relative repo paths in scripts. Machine-specific connection details belong
in ignored local configuration, never tracked source.

Smoke proves execution readiness only. Formal evidence comes from audited raw
runs.
