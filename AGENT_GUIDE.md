# debuffer-skills Agent Guide

This repository is an academic research skill pack. It is not a general
software-engineering framework.

## Repository Contract

```text
skills/<name>/SKILL.md       canonical research skills
skills/<name>/references/    conditional guidance
skills/<name>/scripts/       deterministic research helpers
tools/                       shared academic adapters and validation
tests/                       behavioral and structure checks
.codex-plugin/plugin.json    Codex plugin manifest
.agents/plugins/             repository marketplace entry
```

There are no Codex mirrors, reviewer overlays, custom installers, or generated
duplicate skill trees.

## Invocation Policy

Only these five skills may use implicit invocation:

- `research-repo-architect`
- `research-pipeline`
- `research-lit`
- `research-review`
- `paper-writing`

Other skills should be explicit-only through `agents/openai.yaml` or strict
description boundaries.

## Editing Rules

- Read the existing skill and tests before changing behavior.
- Prefer a reference or deterministic helper over another skill.
- Do not add a skill for a capability available from the Codex marketplace.
- Do not add generic engineering tutorials.
- Do not hard-code machine-specific paths.
- Preserve user changes and do not delete research evidence.
- Do not reintroduce automatic review loops.

## Validation

```bash
python tools/check_skills_inventory.py
python tools/audit_skill_library.py --stdout
python -m pytest tests -q
git diff --check
```

Before release, run:

```bash
python skills/research-repo-architect/scripts/check_portable_paths.py .
```
