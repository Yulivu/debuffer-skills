---
name: research-repo-architect
description: Organize academic research workspaces, scaffold Lite or Standard projects, inventory movable assets, plan safe migrations, and validate portable paths. Use for new research projects, messy project recovery, Windows/macOS migration, dataset/model registries, or research asset protection.
---

# Research Repo Architect

Manage the research workspace before writing code. This skill covers project
structure, recoverability, and cross-platform paths. It does not install skill
packs or execute AutoDL/HPC jobs.

## Workspace Contract

The default logical workspace is:

```text
Research/
|-- datasets/
|-- models/
`-- projects/
```

Resolve roots in this order:

1. explicit CLI arguments;
2. `RESEARCH_DATA_ROOT`, `RESEARCH_MODEL_ROOT`, and
   `RESEARCH_PROJECTS_ROOT`;
3. ignored `.research.local.toml`;
4. tracked `research-workspace.toml`;
5. `RESEARCH_ROOT` with the three conventional child directories.

Never write a machine-specific absolute path into tracked source, config,
templates, tests, or examples.

## Project Levels

Create only two levels and never create empty directories merely to satisfy a
template.

- `lite`: source, scripts, experiment configs/runs, project brief, and asset
  ledger. Use this for early exploration.
- `standard`: add suites, curated results, processed/interim data, evidence,
  paper, theory, and runbook directories only when the project has reached the
  corresponding stage.

Use `scripts/scaffold_research_project.py` for a new project. Use
`scripts/inventory_workspace.py` and `scripts/plan_migration.py` for an existing
messy workspace. The default is read-only analysis.

## Physical Layout

Reusable implementation belongs in `src/<package>/` unless the existing
language or build system has a stronger convention. Keep executable scripts
thin:

- `experiments/configs/`: hand-written experiment intent.
- `experiments/suites/`: reproducible task collections.
- `experiments/runs/`: raw outputs and provenance.
- `experiments/results/`: reviewed, curated results.
- `docs/project/`, `docs/experiments/`, `docs/evidence/`, `docs/paper/`,
  `docs/theory/`, `docs/runbooks/`: durable project memory.

Shared downloadable datasets and public model weights belong under the global
workspace roots, not `data/raw/`. Project-only processed data and trained
checkpoints stay in the project.

## Research Assets

Read `references/asset-policy.md` before moving, deleting, deduplicating, or
changing Git visibility for research assets. Maintain
`docs/project/RESEARCH_ASSETS.yaml`.

Classify assets as:

1. re-downloadable;
2. reproducible from code and config;
3. expensive but reproducible;
4. irreplaceable research asset;
5. unknown provenance or unknown recovery path.

Unknown assets are retained by default. Git-ignored, temporary-looking, or
large files are not proof that a file is disposable.

## Migration

Follow Discover -> Classify -> Plan -> Approve -> Execute -> Validate.

- Scan only user-authorized roots.
- Record project-boundary confidence and unresolved associations.
- Generate a migration map before moving anything.
- Preserve existing entrypoints until imports, commands, tests, and data
  references pass.
- Do not overwrite source data, curated results, checkpoints, or unknown assets.
- Record every approved move in `docs/project/MIGRATION_LOG.jsonl`.

Read `references/migration.md` for the workflow.

## Portable Paths

Read `references/portable-paths.md`. Run
`scripts/check_portable_paths.py` before every release package or cross-machine
migration. Generated code must use `pathlib`, relative project paths, or the
workspace resolver. Runtime provenance may record resolved machine paths, but
release packaging must redact them.

## Validation

Run:

```bash
python scripts/scaffold_research_project.py --help
python scripts/inventory_workspace.py --help
python scripts/plan_migration.py --help
python scripts/validate_workspace.py <workspace-or-project>
python scripts/check_portable_paths.py <project>
```

Report the artifact paths, unresolved assets, migration risks, and validation
commands actually run.
