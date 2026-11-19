# Research Migration

## Discover

Scan only explicitly authorized roots. Detect Git repositories, packages, run
manifests, configs, datasets, checkpoints, figures, tables, and external path
references. Produce project-boundary confidence and unresolved associations.

## Classify

Classify every proposed move or deletion using `asset-policy.md`. Never infer
value from size or Git state.

## Plan

Write a table:

```text
current path | destination | asset class | reason | risk | rollback | validation
```

Include a no-move option for ambiguous assets.

## Approve

The user must approve destructive or cross-root operations. Dry-run first.

## Execute

Move in small phases. Preserve old entrypoints until imports, commands, and
tests pass. Append every operation to `MIGRATION_LOG.jsonl`.

## Validate

Verify:

- source imports and package installation;
- config path resolution;
- dataset/model references;
- one tiny experiment;
- Git status and ignore rules;
- no unresolved absolute path in tracked files.
