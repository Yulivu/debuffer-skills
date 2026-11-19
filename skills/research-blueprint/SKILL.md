---
name: research-blueprint
description: Create a detailed executable research plan after Idea Freeze, including positioning corrections, formal method layers, theory obligations, datasets, baselines, claim-driven experiments, numeric gates, pivots, timeline, reproducibility, risks, and paper packaging.
---

# Research Blueprint

Create `docs/project/RESEARCH_BLUEPRINT.md` and
`docs/project/BLUEPRINT_GATE.md`.

## Required Structure

Use:

```text
0. progress table
1. background and motivation
2. problem definition and boundary
3. raw-idea correction and positioning
4. method layers and inference
5. theory and proof obligations
6. capability matrix
7. datasets, tasks, and protocol
8. baselines and controls
9. claim-evidence-experiment map
10. metrics and decision gates
11. run order and timeline
12. compute and AutoDL/HPC plan
13. implementation and repository plan
14. reproducibility
15. risks, counterexamples, and pivots
16. expected paper package
17. current gaps and next gate
18. notation, derivations, reference ledger
```

The plan must distinguish expected outcomes from observed results. Use
`unknown` or `gap` when evidence is absent.

## Quality Standard

Every central claim needs:

- a mechanism or theoretical reason;
- at least one experiment that can falsify it;
- a baseline or control that isolates the explanation;
- a predeclared numeric or mechanical gate;
- a failure interpretation and pivot.

Do not create decorative sections or duplicate the manuscript.

## Gate

`BLUEPRINT_GATE.md` returns `PASS`, `CONDITIONAL`, or `BLOCKED`, names the next
allowed stage, and lists unresolved evidence.
