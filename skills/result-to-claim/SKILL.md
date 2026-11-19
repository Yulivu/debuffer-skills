---
name: result-to-claim
description: Judge what an audited experiment result supports, what it does not support, and what evidence is still missing. Use after formal runs and before paper planning, ablations, or claims.
---

# Result To Claim

Separate measurement from interpretation.

## Inputs

Read raw run bundles, the frozen experiment plan, `metrics.json`,
`resolved_config.yaml`, `run_metadata.json`, and the evidence ledger. If a
result path or metric value cannot be verified, mark the claim blocked.

## Claim Ledger

For each intended claim record:

```text
claim
supporting runs
metric and comparison
effect size and uncertainty
confounds
scope
status
```

Statuses: `supported`, `partial`, `not_supported`, `blocked`.

Do not average away missing runs, mix evaluation protocols, or promote a
post-hoc subgroup result without labeling it as exploratory.

## Output

Write `CLAIMS_FROM_RESULTS.md` and update the evidence ledger. Route blocked
claims to `experiment-plan` or `experiment-audit`, not to paper writing.
