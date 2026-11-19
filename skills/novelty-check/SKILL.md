---
name: novelty-check
description: Compare a research candidate with recent and adjacent literature, distinguish direct and partial overlap, and identify the exact remaining delta. Use before implementation when a candidate may be novel.
---

# Novelty Check

Novelty is a claim about the closest prior work, not a general statement that
the topic is popular.

## Workflow

1. Extract the candidate's problem, assumptions, method delta, and claimed
   capability.
2. Search the closest method families and recent venue papers.
3. Build a comparison table:

```text
paper
problem
mechanism
required assumptions
evidence
overlap type
remaining difference
```

4. Classify overlap as `direct`, `partial`, `incomparable`, or
   `insufficient-evidence`.
5. Identify the strongest paper that could make the candidate incremental.
6. State the minimum experiment or argument that separates the candidate.

Do not infer novelty from absence in a small search. Record search coverage and
unresolved sources.
