# Storage And Shared Assets

Use the server project registry and migration guide before choosing a path:

```text
WORKSPACE_REGISTRY  $HOME/Yuli/PROJECTS.yaml
WORKSPACE_GUIDE     $HOME/Yuli/WORKSPACE_MIGRATION.md
```

Canonical roots:

```text
CODE_ROOT       $HOME/Yuli/projects/<project>
PROJECT_DATA    /data/yuli/projects/<project>
DATASETS        /data/yuli/datasets
MODELS          /data/yuli/models
```

Verified shared-root permissions:

```text
/data/yuli/datasets  drwxrwsr-x  wml:data
/data/yuli/models    drwxrwsr-x  wml:data
```

The setgid bit is enabled, the `data` group has read/write/execute permission,
and the shared `wml` account is a member of `data`. A write probe by `wml`
succeeded in both roots. These roots are **shared writable namespaces**.
The versioning rules below are collaboration rules, not filesystem-enforced
read-only permissions.

`$HOME` is the `wml` account home. The code root uses uppercase `Yuli`.
Do not create project code under `$HOME/yuli`.

Project names must match the canonical names and exceptions in
`PROJECTS.yaml`; do not derive a path from a package name, GitHub repository
name, or old experiment label.

## System Code

- Keep code and small hand-written configuration under `CODE_ROOT`.
- Old one-level paths under `$HOME/Yuli` may be compatibility symlinks.
- Do not use an old path for new files, new project registration, or new
  documented commands.
- Do not move active project or worktree directories.

## Project Data

Expected project-only structure under `PROJECT_DATA`:

```text
data/
models/
envs/
runs/
checkpoints/
logs/
cache/
artifacts/
```

Project-local models are trained exports, adapters, or checkpoints. They are
not the shared public-model registry.

Do not place large datasets, environments, checkpoints, or caches in the home
directory, `DATASETS`, or `MODELS`.

## IPAD Active Exception

The current IPAD paths are:

```text
/data/yuli/projects/TPAMI_IPAD -> ipad_tpami
/data/yuli/projects/ipad_tpami  # active physical directory
```

Use the canonical alias for new project references only after verifying that
the running jobs remain compatible. Do not rename or move `ipad_tpami` while
any IPAD job has an active working directory or data path there.

## Shared Datasets

- Publish shared, re-downloadable research datasets under:

```text
/data/yuli/datasets/<dataset-id>/<revision>/
```

- Record source, revision, expected size, checksum, access conditions, and
  provenance manifest.
- Download or repair in project-local staging, for example
  `PROJECT_DATA/cache/downloads/datasets/<dataset-id>/`.
- Publish by same-filesystem rename/copy only after size and checksum checks.
- Add a new revision instead of overwriting an existing shared dataset in
  place unless its owner explicitly approves replacement.
- Keep derived features and run outputs in `PROJECT_DATA`, not `DATASETS`.
- `/data/yuli/raw_data` is a legacy compatibility alias. Do not use it for new
  writes or manifests.

## Shared Models

- Publish shared public or reusable models under:

```text
/data/yuli/models/<model-id>/<revision>/
```

- Stage downloads under `PROJECT_DATA/cache/downloads/models/<model-id>/`.
- Verify file count, byte size, checksums, and expected model files before
  publishing.
- Add a new model revision instead of overwriting another user's existing
  version unless its owner explicitly approves replacement.
- Do not place project checkpoints, private data, credentials, mutable Hugging
  Face caches, or temporary downloads in `MODELS`.
- `/data/yuli/weights` is a legacy compatibility alias. Do not use it for new
  writes.

## Legacy Compatibility Paths

These may remain during the transition:

```text
/data/yuli/cvpr2     -> projects/CVPR_TIMBRE
/data/yuli/TierRank  -> projects/WWW_TierRank
/data/yuli/weights   -> models
/data/yuli/raw_data  -> datasets/ACL_SeaHaze
```

Read existing references through these aliases only when necessary. New
documentation, configs, commands, and downloads must use canonical paths.

## Safe Listing

```bash
df -h /data/yuli
du -sh /data/yuli/datasets/* 2>/dev/null
du -sh /data/yuli/models/* 2>/dev/null
```

Do not recursively scan the entire shared filesystem just to find a project.
For full usage, scan the physical mergerfs branches separately and avoid
multiple heavy scans on the same disk.
