# Asset Manifest

## Project Assets

- Datasets: none. This repository contains skill definitions and scripts, not
  project research data.
- Pretrained models: none.
- Checkpoints: none.
- Formal experiment outputs: none.
- The tracked repository is sufficient to reconstruct the project.

## Pro6000

No project-specific Pro6000 files are required for migration. The `pro6000-hpc`
skill documents generic shared-host conventions only:

```text
PROJECT_DATA    /data/yuli/projects/<project>
RAW_DATA        /data/yuli/raw_data
SHARED_WEIGHTS  /data/yuli/weights
```

These paths are operational references, not assets belonging to this
repository. Connection values and credentials must remain in environment
variables or ignored local configuration and must not enter Git or the ZIP.

## Mac Placement

- Future downloaded datasets belong under `Research/datasets/`.
- Future downloaded model weights belong under `Research/models/`.
- This project needs no large local dataset, model, checkpoint, or sample on
  Mac.
- No asset verification against Pro6000 is required unless a future experiment
  explicitly adopts a project resource.
