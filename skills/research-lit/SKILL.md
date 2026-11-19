---
name: research-lit
description: Find, verify, deduplicate, read, and synthesize academic literature across arXiv, published venues, open citation graphs, local libraries, and persistent research notes. Use for related work, gap maps, closest prior work, and reference discovery.
---

# Research Literature

Search for evidence, not plausible-sounding citations.

## Source Order

Use available sources in this order:

1. user-provided PDFs, bibliography, Zotero export, Obsidian notes, and local
   paper library;
2. DOI, publisher, arXiv, Crossref, DBLP, OpenAlex, and Semantic Scholar;
3. general web search only for discovery or non-scholarly artifacts.

An abstract is sufficient for screening, not for verifying a specific claim.
Read the relevant full-text section before claiming that a paper supports a
statement.

## Identity And Deduplication

Assign one canonical identity per paper: DOI when available, otherwise arXiv
ID, then a stable title/author/year key. Deduplicate preprint and published
versions while retaining both provenance records.

## Workflow

1. Restate the research question and the evidence needed.
2. Search broad, adjacent, and competing method families.
3. Build a source ledger with canonical ID, access status, and relevance.
4. Read the closest papers deeply enough to identify assumptions, mechanism,
   evaluation, and failure boundary.
5. Produce a synthesis grouped by problem and method, not a paper-by-paper
   list.
6. Preserve exact source locators for every important claim.
7. If `research-wiki/` exists, update it through `research-wiki`.

## Verification

For references that may enter a paper, dispatch `citation-audit`. Do not use
an LLM summary as proof that a paper exists or makes a claim.

## Output

Prefer:

- `docs/evidence/LITERATURE_MAP.md`
- `docs/evidence/CLOSEST_WORK.md`
- `docs/evidence/SOURCE_LEDGER.yaml`

Every conclusion states its evidence status: supported, partial, conflicting,
or unresolved.
