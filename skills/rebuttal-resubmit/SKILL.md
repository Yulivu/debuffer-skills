---
name: rebuttal-resubmit
description: Draft a grounded response to reviewer concerns or plan a text-only resubmission to another venue. Use for rebuttals, revision plans, reviewer coverage checks, and venue migration.
---

# Rebuttal And Resubmit

Handle post-submission work without inventing new evidence.

## Rebuttal

Parse each reviewer concern into:

```text
id
type
claim
evidence requested
available evidence
response mode
scope boundary
```

Answer with evidence. If a requested experiment was not run, say so and either
provide the closest existing evidence or define the limitation precisely. Do
not imply unavailable evidence exists.

## Resubmission

For a new venue:

1. create a sibling copy;
2. audit anonymity, formatting, claims, citations, and proof consistency;
3. allow only text and formatting changes unless the user explicitly authorizes
   new experiments;
4. preserve the prior submission;
5. record every change and unresolved issue.

## Output

- `ISSUE_BOARD.md`
- `REBUTTAL_DRAFT.md`
- `REVISION_PLAN.md`
- `RESUBMIT_REPORT.json`

Never claim that a reviewer concern is resolved unless the corresponding
evidence or text change is present.
