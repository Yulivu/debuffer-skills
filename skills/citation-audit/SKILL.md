---
name: citation-audit
description: Verify citation existence, canonical metadata, retractions, duplicate or unused entries, and claim-level source support using BibGuard and primary scholarly sources. Use before submission or when references may be hallucinated.
---

# Citation Audit

Use BibGuard as the verification engine. Do not reimplement bibliography
parsing, DOI lookup, metadata comparison, or retraction checks.

## Workflow

1. Run BibGuard in strict mode on the paper and bibliography.
2. Read its JSON and Markdown reports.
3. For every citation, preserve: canonical ID, source records, metadata match,
   retraction status, and source locator.
4. For claim-level support, read the cited section or page. An abstract alone is
   not enough for a narrow factual claim.
5. Mark `EXACT_MATCH`, `MINOR_VARIANT`, `MISMATCH`, `NOT_FOUND`,
   `RETRACTED_OR_WITHDRAWN`, `CONTEXT_UNSUPPORTED`, or `UNVERIFIABLE`.
6. Fail the gate if any required claim is unverified or unsupported.

The current `scripts/run_bibguard.py` locates the installed BibGuard CLI. If it
is unavailable, stop with the exact setup requirement. Do not invent a passing
report.

## Output

- `paper/CITATION_AUDIT.md`
- `paper/CITATION_AUDIT.json`
- per-claim locator records

"100% correct" means zero unresolved items in the declared audited population.
It does not mean an automated tool can prove semantic intent without reading
the source.
