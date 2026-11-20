---
name: pro6000-hpc
description: Use the Pro6000 shared GPU server safely for academic experiments, including yuli project storage, raw data, shared weights, GPU0/1 allocation, network downloads, long-running jobs, result transfer, and cleanup. Use only when the user explicitly requests Pro6000 or yy_pro6000x4 operations.
---

# Pro6000 HPC

This is a machine-specific remote GPU skill, peer to `autodl-hpc`.

Use it only when Pro6000 is explicitly named. Do not infer Pro6000 from a
generic request to run on a GPU.

## Credentials

Read `references/connection.md` only when establishing or repairing a
connection. Connection values come from local environment variables or ignored
local configuration:

```text
PRO6000_HOST
PRO6000_PORT
PRO6000_USER
PRO6000_IDENTITY_FILE
```

Never commit or print private keys, passwords, tokens, subscriptions, cookies,
host-key fingerprints, or resolved connection profiles.

## yuli Storage Contract

`yuli` has access to the shared Pro6000 roots:

```text
CODE_ROOT       $HOME/yuli/<project>
PROJECT_DATA    /data/yuli/projects/<project>
RAW_DATA        /data/yuli/raw_data
SHARED_WEIGHTS  /data/yuli/weights
```

Read `references/storage-and-raw-data.md` before moving data or weights.

- Keep code and small configs in `CODE_ROOT`.
- Keep project environments, logs, cache, checkpoints, processed data, and run
  outputs in `PROJECT_DATA`.
- Use `RAW_DATA` as the canonical raw-data root.
- Treat `SHARED_WEIGHTS` as read-only during ordinary experiments.
- Never overwrite or delete another member's directory or an existing shared
  dataset/model version.

## GPU And Environment

Read `references/gpu-and-runtime.md` before launching compute.

- Only GPU0 and GPU1 may be used.
- GPU2 and GPU3 are forbidden.
- Resolve allowed GPUs by UUID and check current memory and processes.
- One heavy experiment per allowed GPU.
- Default to at most 24 CPU threads per task.
- Keep uv, Python, Hugging Face, Torch, XDG caches, and project environments
  under `PROJECT_DATA`.
- Do not use `sudo` or modify system Python, CUDA, drivers, or global shell
  configuration.

## Network

Read `references/network.md` for fake-IP, mihomo, GitHub, Hugging Face, codeload,
and mirror behavior.

Treat route inspection as read-only. Do not modify `/etc/hosts`, mihomo,
system routes, or proxy configuration without explicit approval. Do not disable
TLS verification.

For downloads through an approved temporary relay, read
`references/download-relay.md`. The relay is a transfer mechanism, not a
credential store.

## Execution Gate

Read `references/remote-runbook.md`.

1. Validate local connection configuration without printing values.
2. Run read-only host, disk, memory, and GPU checks.
3. Confirm code revision and project paths.
4. Run a tiny smoke task on GPU0 or GPU1.
5. Record PID, GPU UUID, log, output directory, and expected completion signal.
6. Run the approved experiment.
7. Collect results with size and checksum verification.
8. Stop only the confirmed project PID on failure or completion.

Do not shut down the shared Pro6000 machine. Shutdown is never part of this
skill.

## Artifacts

Use `assets/PRO6000_PROJECT_CONTRACT.template.md` when a project needs a
machine-specific run contract.

Record:

- code path and Git commit;
- project data path;
- raw-data dataset IDs and verification;
- shared model IDs and read-only paths;
- allowed GPU and UUID;
- environment lock;
- smoke, formal run, logs, and result transfer.

Smoke success proves execution readiness only. It is not paper evidence.
