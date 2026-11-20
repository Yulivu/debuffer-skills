# Migration Handoff

## Project Identity

- User-assigned package name: `debuffer_skills`
- Windows source: `C:/Users/debuf/Desktop/debuffer-skills`
- Original directory name: `debuffer-skills`
- GitHub repository: `Yulivu/debuffer-skills`
- Remote: `git@github.com:Yulivu/debuffer-skills.git`
- Code package name: not applicable; this is a skill repository, not a Python
  package.

This repository maintains an evidence-grounded academic skill pack for idea
selection, method-paper planning, literature work, experiments, auditing,
writing, and paper delivery. It currently contains 28 canonical skills and no
automatic review loop.

## Migration State

- The migration baseline was branch `codex/academic-skill-overhaul`.
- `origin/master` matched the baseline before the migration documentation commit.
- The cleaned tree retains `skills/`, `tools/`, `tests/`, the plugin manifest,
  and the repository marketplace entry.
- `AGENT_GUIDE.md` was merged into the single root `AGENTS.md`.
- A tracked, malformed HTML download named `-w` was removed.
- No project datasets, downloaded models, checkpoints, or formal results exist
  in this repository.

## Current Structure And Entry Points

```text
AGENTS.md
ASSET_MANIFEST.md
MIGRATION_HANDOFF.md
README.md
skills/<skill-name>/SKILL.md
tools/
tests/
docs/SKILLS_CATALOG.md
.codex-plugin/plugin.json
.agents/plugins/marketplace.json
```

Primary operation is skill invocation after installing the `debuffer` Codex
plugin. Repository validation entry points are:

```bash
python tools/check_skills_inventory.py
python tools/audit_skill_library.py --stdout
python -m pytest tests -q
python skills/research-repo-architect/scripts/check_portable_paths.py .
git diff --check
```

The skill catalog is in `docs/SKILLS_CATALOG.md`. Automatic entries are
`research-repo-architect`, `research-pipeline`, `research-lit`,
`research-review`, and `paper-writing`; all other skills are explicit workflow
or audit entries.

## Shared Resources

See `ASSET_MANIFEST.md`. This repository has no data, model, checkpoint, or
formal-result asset on Pro6000. The included `pro6000-hpc` skill is generic
operational guidance and contains no credentials.

## GitHub

- Remote: `git@github.com:Yulivu/debuffer-skills.git`
- Working branch: `codex/academic-skill-overhaul`
- Release branch: `master`
- The migration documentation commit must be present on both branches before
  the ZIP is treated as synchronized.
- The ZIP intentionally omits `.git`; restore version control from GitHub.

## TO NEW MAC CODEX AGENT

1. Read `MIGRATION_HANDOFF.md`, `README.md`, `AGENTS.md`, and
   `ASSET_MANIFEST.md`.
2. Distinguish the package name `debuffer_skills`, the old directory name
   `debuffer-skills`, the GitHub repository `Yulivu/debuffer-skills`, and the
   absence of a Python package name.
3. Confirm the project is located at
   `Research/projects/debuffer_skills/`.
4. Search for dependencies on the old Windows directory, drive letters, user
   home paths, and machine-specific absolute paths.
5. Check the Git remote, branch, and worktree, then restore the normal GitHub
   workflow from `Yulivu/debuffer-skills`.
6. Use the configured Mac environment; do not assume local CUDA is available.
7. Do not download datasets, model weights, checkpoints, or non-existent formal
   outputs; this repository has none.
8. Run the repository validation commands and a lightweight plugin validation.
9. Confirm the Pro6000 guidance remains credential-free and that no project
   server assets are expected.
10. Record acceptance results, then continue normal skill development.
