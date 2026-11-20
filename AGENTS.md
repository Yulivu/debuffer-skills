# debuffer-skills Agent Guide

This repository is an academic research skill pack, not a general software
engineering framework.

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
- Use relative paths, dynamic project roots, environment variables, or ignored
  local configuration. Do not commit machine-specific absolute paths.
- Preserve user changes and never delete uncertain research assets.
- Do not reintroduce automatic review or revision loops.
- Do not commit datasets, downloaded weights, checkpoints, run outputs, secrets,
  or connection details.

## Validation

```bash
python tools/check_skills_inventory.py
python tools/audit_skill_library.py --stdout
python -m pytest tests -q
python skills/research-repo-architect/scripts/check_portable_paths.py .
git diff --check
```
