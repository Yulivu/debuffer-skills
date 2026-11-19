---
name: research-wiki
description: Maintain a persistent, evidence-linked research knowledge base for papers, ideas, experiments, and claims. Use when the project needs long-lived memory across sessions rather than rediscovering prior evidence.
---

# Research Wiki

Use the wiki only when the project benefits from persistent cross-session
memory. Keep it as a compact file-based ledger.

## Entities

- papers: canonical ID, metadata, access status, findings, limitations;
- ideas: problem, thesis, evidence status, kill condition;
- experiments: config, run path, result, integrity status;
- claims: statement, support, scope, status.

Link entities by stable IDs. Preserve source paths and timestamps. Do not store
unverified model summaries as facts.

## Hygiene

Do not capture transient tool failures or negative capability claims. Store the
fix, configuration, or workaround instead.

Read `references/examples.md` before changing the schema. Keep the canonical
query pack and indexes regenerable from source records.
