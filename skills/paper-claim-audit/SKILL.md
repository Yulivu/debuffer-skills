---
name: paper-claim-audit
description: Audit every paper number, comparison, figure/table statement, and scope claim against raw result files and the evidence ledger. Use before submission to detect claim drift and unsupported prose.
---

# Paper Claim Audit

Audit paper-to-evidence fidelity without rewriting the paper.

## Procedure

1. Extract every sentence containing a number, comparative claim, causal
   statement, or scope statement.
2. Link it to raw evidence and the permitted claim status.
3. Compare the exact value, direction, condition, and denominator.
4. Check whether "best", "consistently", "significant", "robust", or "general"
   matches the tested scope.
5. Mark `PASS`, `WARN`, `FAIL`, or `BLOCKED`.

Do not accept a result summary as evidence if the raw file is available. Do not
silently weaken a claim to `not supported` if the paper can cite a valid
adjacent result; report the exact correction needed.

## Output

Write `paper/PAPER_CLAIM_AUDIT.md` and `.json` with claim IDs and evidence
locators.
