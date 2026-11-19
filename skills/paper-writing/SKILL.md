---
name: paper-writing
description: Write and revise an evidence-grounded academic manuscript, enforce the user's writing principles, organize Results by questions, preserve claim scope, and integrate venue templates without inventing facts. Use for drafts, section rewrites, paper review, or preparation from audited results.
---

# Paper Writing

Write only from audited evidence and the frozen research narrative. Do not
start manuscript drafting from smoke tests, pilot runs, or unverified results.

## Writing Gates

Before drafting:

1. Read `docs/paper/PAPER_PLAN.md` and the evidence ledger.
2. Confirm that every major claim maps to result files or accepted theory.
3. Identify the strongest defensible contribution and its scope.
4. Stop and produce a gap report if formal evidence is missing.

During drafting, apply these references:

- `references/core-writing.md`: Evidence, Novelty, Contribution, Scope.
- `references/results-section.md`: question-driven Results.
- `references/contribution-levels.md`: heuristic versus mechanism versus theory.
- `references/manuscript-rules.md`: section, paragraph, abstract, and baseline rules.
- `references/publishing-principles.md`: publication narrative without
  inventing, suppressing, or overstating evidence.
- `references/experiments.md`: experiment package, main table, case study,
  ablation, and A+B contribution tests.
- `references/framework-figure.md`: what Figure 1 must communicate when the
  user requests a framework figure. Use standard plotting or drawing tools;
  there is no separate drawing skill.
- `references/prose.md`: concise academic prose, terminology, and consistency.

## Non-Negotiable Integrity

- Never add a scientific fact, result, citation, baseline, or limitation that
  is absent from the supplied evidence.
- Do not hide a required loss, contradiction, failed condition, or safety
  limitation.
- Select the strongest evidence-supported story, but keep the comparison and
  conclusion scope exact.
- Avoid self-weakening filler such as "unfortunately", "only", or broad
  negative generalizations when they are not required by the evidence.

## Workflow

1. Build a claim-evidence-outline map.
2. Draft one section at a time from the map.
3. Run the user's manuscript rules against the entire draft.
4. Rebuild Results around 3-4 reader questions, then renumber figures by first
   citation.
5. Run reverse-outline and terminology checks.
6. Hand off to `citation-audit`, `paper-claim-audit`,
   `paper-math-consistency-audit`, or `experiment-writeup-audit` as needed.
7. Stop before packaging; use the dedicated packaging skills.

## Output

Preserve the manuscript's existing structure unless the user asks for a
rewrite. Report changed sections, evidence gaps, and unresolved author
decisions separately.
