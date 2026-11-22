# Storage, Raw Data, And Shared Weights

Use the `wml` account paths directly:

```text
CODE_ROOT       $HOME/Yuli/<project>
PROJECT_DATA    /data/yuli/projects/<project>
RAW_DATA        /data/yuli/raw_data
SHARED_WEIGHTS  /data/yuli/weights
```

`$HOME` is the `wml` account home. The code root uses uppercase `Yuli`.
Do not create project code under `$HOME/yuli`.

## Project Data

Create the project-specific structure under `PROJECT_DATA`:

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

Do not place large datasets, environments, checkpoints, or caches in the home
directory or shared weights root.

## Raw Data

- `RAW_DATA` is the canonical immutable dataset area.
- Read existing raw datasets in place.
- Do not modify a file after it becomes a canonical raw dataset.
- Download or repair a dataset in `PROJECT_DATA/data/staging`.
- Record source, version/revision, expected byte size, checksum, and access
  conditions.
- Add a new raw dataset only under a new stable dataset/version directory.
- If replacement is requested, retain the old version until the user approves
  archive or removal.

Suggested publication shape:

```text
/data/yuli/raw_data/<dataset-id>/<version>/
```

Never store the output of a project run in `RAW_DATA`.

## Shared Weights

- Treat `/data/yuli/weights` as shared read-only infrastructure.
- Reuse existing model directories through direct paths or project-local
  symlinks.
- Stage a new public model under `PROJECT_DATA/models/staging`.
- Verify file count, byte size, and checksums before publishing a new version.
- Do not put project checkpoints, private data, credentials, mutable Hugging
  Face caches, or temporary downloads in shared weights.

## Safe Listing

```bash
df -h /data/yuli
du -sh /data/yuli/raw_data/* 2>/dev/null
du -sh /data/yuli/weights/* 2>/dev/null
```

Do not recursively scan the entire shared filesystem just to find a project.
