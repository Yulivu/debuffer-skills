---
name: anonymous-code-package
description: Prepare an anonymized academic code release from a reproducible source snapshot, remove identity and infrastructure leaks, verify the package in a clean environment, and prepare it for anonymous.4open.science.
---

# Anonymous Code Package

Start from the code snapshot that produced the reported results, not merely the
latest working directory.

## Release Snapshot

Use existing repository tools:

- `git archive` for a deterministic source snapshot;
- `git-filter-repo` only when history is intentionally included and contains
  identity leaks;
- `gitleaks` and `trufflehog` for secrets;
- `ripgrep` for names, emails, institutions, server hosts, and local paths.

Do not implement a private anonymization service.

## Package Hygiene

Remove or replace:

- author names, affiliations, acknowledgements, personal URLs;
- internal repository links, server names, usernames, keys, tokens;
- paper/submission wording and reviewer traces;
- caches, checkpoints not required for reproduction, private data;
- machine-specific scheduling code that cannot run publicly.

Keep:

- model, training, evaluation, and metric code used for reported results;
- configs needed to reproduce representative results;
- tests and a neutral README;
- third-party licenses and source records.

## Verification

1. Extract into a clean directory.
2. Install from documented dependencies.
3. Run tests and a data-free quick start.
4. Run `research-repo-architect/scripts/check_portable_paths.py`.
5. Review every URL and third-party attribution.

## 4open

Use `anonymous.4open.science` as the external anonymization service. Publish
from a sanitized GitHub repository snapshot when supported. Do not invent an
upload API. Record the final anonymous URL and verify it in a private browser.

Read `references/release-checklist.md` before delivery.
