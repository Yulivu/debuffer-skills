# Run Bundle Contract

Every run should write:

```text
metrics.json
summary.md
resolved_config.yaml
run_metadata.json
stdout.log
stderr.log
```

`run_metadata.json` records command, UTC time, duration, code commit, dirty
state, platform, environment, seeds, and artifact inventory.

Raw runs stay under `experiments/runs/`. Curated tables and figures are created
later from audited raw runs. Smoke and pilot output must remain distinguishable
from formal evidence.
