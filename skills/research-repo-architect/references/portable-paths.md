# Portable Path Contract

Use this contract for all generated research code, scripts, configs, templates,
and tests.

## Resolution Order

```text
CLI argument
  > RESEARCH_* environment variable
  > .research.local.toml
  > research-workspace.toml
  > RESEARCH_ROOT/<conventional child>
```

## Allowed

- `pathlib.Path` and `os.path.join`.
- project-relative paths.
- paths resolved from the central path helper.
- placeholders such as `<PROJECT_ROOT>` in templates.
- runtime provenance containing a resolved path when the artifact is ignored.

## Forbidden In Tracked Files

- Windows drive-letter paths.
- `/Users/<name>`, `/home/<name>`, `/root/...`, and `/mnt/...`.
- machine hostnames or mounted dataset paths.
- directory concatenation with string `+`.
- committing `.research.local.toml`.

## Runtime And Release

Runtime logs may retain local paths for reproducibility. Release packages must
redact them. Do not remove provenance from local run metadata without replacing
it with a portable equivalent.

Run `scripts/check_portable_paths.py` as a blocking gate.
