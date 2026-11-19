# Research Asset Policy

Path, extension, size, and Git status are not enough to determine value.

## Classes

1. `redownloadable`: public data or model recoverable from a stable source.
2. `regenerable`: reproducible from code, config, and deterministic inputs.
3. `expensive_regenerable`: reproducible only with substantial compute/time.
4. `irreplaceable`: unique labels, annotations, decisions, trained adapters,
   failed-run evidence, human labor, or non-reproducible state.
5. `unknown`: provenance or recovery path cannot be established.

## Required Record

```yaml
id:
project:
path:
bytes:
source:
revision:
checksum:
recovery_method:
class:
evidence:
git_policy:
backup_policy:
related_runs:
```

Unknown assets are retained. Deletion or overwrite requires an inventory record,
an approved migration plan, and a rollback path.

Do not treat `checkpoints/`, `outputs/`, ignored directories, or temporary
names as proof that an artifact is disposable.
