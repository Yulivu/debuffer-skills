---
name: paper-math-consistency-audit
description: Audit a LaTeX manuscript for symbol, equation, theorem, notation, appendix, and cross-section consistency. Use when formulas or theory statements may drift across drafts.
---

# Paper Math Consistency Audit

Build one source-of-truth ledger for:

- symbols and definitions;
- equation labels;
- theorem, lemma, and assumption statements;
- parameter dependencies;
- appendix restatements;
- references from the main text.

Then check:

- repeated symbols with different meanings;
- equations referenced inconsistently;
- assumptions omitted in a restatement;
- theorem claims broader than the proof;
- unused or duplicate macros;
- notation drift across sections.

Use deterministic LaTeX parsing where possible and manual reading for semantic
equivalence. Report the issue location and the exact inconsistency.
