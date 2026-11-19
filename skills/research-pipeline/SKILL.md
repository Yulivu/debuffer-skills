---
name: research-pipeline
description: Orchestrate an academic research project from direction or reference materials through idea selection, method freeze, executable blueprint, and experiment plan. Use for end-to-end research planning with human checkpoints.
---

# Research Pipeline

Coordinate the research argument. Do not implement experiments or write the
manuscript in this skill.

## Flow

```text
startup classification
  -> research-lit
  -> idea-discovery
  -> method-paper-gate
  -> user selection
  -> research-refine
  -> research-blueprint
  -> experiment-plan
  -> experiment-runner / autodl-hpc
  -> result-to-claim and experiment audits
  -> paper-plan
  -> paper-writing
```

Use explicit user checkpoints after candidate selection, blueprint freeze, and
formal-run approval. A non-response is not approval.

## Startup Modes

Classify the project as `venue-only`, `reference-paper`, `reference-codebase`,
`idea-doc`, `existing-repo`, or `partial-results`. The classification controls
which artifacts are required, not which claims are allowed.

## Required Artifacts

- `idea-stage/IDEA_REPORT.md`: landscape, candidates, evidence status.
- `idea-stage/METHOD_PAPER_GATE.md`: method-primary or blocked.
- `refine-logs/FINAL_PROPOSAL.md`: frozen problem and method thesis.
- `docs/project/RESEARCH_BLUEPRINT.md`: executable research design.
- `docs/project/BLUEPRINT_GATE.md`: pass, conditional, or blocked.
- `refine-logs/EXPERIMENT_PLAN.md`: claims, controls, gates, run order.

Keep routine status in `PROJECT_STATUS.md` and `docs/project/NEXT_ACTIONS.md`.
Do not generate every possible artifact upfront.

## Review Boundary

When external review is needed, dispatch `research-review`. It prepares a
review packet for a separate conversation. Do not create an automatic review
loop, do not claim that a review happened, and do not accept work because no
review was requested.

## Claim Discipline

Every stage must preserve the same problem anchor and claim boundary. If new
evidence changes the problem, record a structural pivot explicitly. Do not
silently broaden the paper or turn a failed method into an audit paper.

## Output

Return the current phase, accepted artifact, unresolved evidence gaps, and the
single next allowed action. Stop when a human decision or external evidence is
required.
