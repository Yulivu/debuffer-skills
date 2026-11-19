# Literature Providers

Use deterministic repository helpers when available:

```text
tools/arxiv_fetch.py
tools/semantic_scholar_fetch.py
tools/openalex_fetch.py
tools/deepxiv_fetch.py
tools/exa_search.py
tools/verify_papers.py
```

Pass provider results through canonical-ID deduplication before synthesis.
Provider disagreement is evidence of uncertainty, not permission to choose the
record that best matches the desired citation.

Local Zotero, Obsidian, bibliography, and PDF libraries take precedence when
the user supplied them.
