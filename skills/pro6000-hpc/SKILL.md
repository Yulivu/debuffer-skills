---
name: pro6000-hpc
description: Use the pro6000 or Pro6000 shared GPU server safely for academic experiments when the user explicitly names pro6000, Pro6000, Pro 6000, pro6000-hpc, yy_pro6000x4, the wml account, or the Yuli code area. Covers the canonical $HOME/Yuli/projects and /data/yuli/{projects,datasets,models} layout, timed GPU0-3 windows, network downloads, local-only version-control assumptions, long-running jobs, result transfer, cleanup, and hard-stopped authentication changes. Do not infer Pro6000 from a generic GPU request.
---

# Pro6000 HPC

This is a machine-specific remote GPU skill, peer to `autodl-hpc`.

## Authentication Hard Stop

This rule has higher priority than every execution, transfer, and repair
workflow in this skill.

- Asset migration and authentication changes are separate tasks.
- Treat `~/.ssh`, `authorized_keys`, `known_hosts`, `sshd_config`, and their
  file or directory permissions as immutable production configuration during
  asset migration.
- Do not modify authentication entries in `authorized_keys`, `sshd_config`,
  SSH keys, or `known_hosts` while migrating assets.
- Do not run `chmod`, `chown`, `rm`, or `mv` on those authentication objects
  during asset migration.
- If the target host has only one shared login credential set, those
  authentication entries are read-only. Stop rather than repairing access
  inside the current task.
- Assert permissions with `scripts/check_ssh_permissions.py`. A mismatch is a
  hard stop that must be reported, never repaired automatically.
- Before an explicitly authorized authentication change, require both the
  current primary SSH session and a second independent SSH session, admin
  console, or physical terminal. Keep the current session open until a new
  login succeeds.
- Use only the backed-up, atomic, independently verified temporary-key state
  machine in `references/auth-change-safety.md`.
- Do not automatically clean up a temporary migration key. Removal is a
  separate rollback step after the original key count, fingerprints, and login
  path are verified.
- Do not use inline `grep`, shell substitution, or `rm -f` to remove keys.
- If the marker is empty, the authorization file would become empty, or the
  original key cannot be verified, enter `SSH_LOCKOUT` and stop.
- During `SSH_LOCKOUT`, do not restart SSH, reload the host, or reboot. Keep
  every live session open until a backup channel is proven.

No second independent channel means no authentication change.

Permission violations are evidence of `StrictModes` lockout risk. Report them
and stop; do not run `chmod` to make login work.

## Activation

Load this skill when the user explicitly uses any of these cues:

- `pro6000`, `Pro6000`, `Pro 6000`, or `pro6000-hpc`;
- `yy_pro6000x4`;
- the `wml` account or the `Yuli` code area;
- Pro6000 storage, GPU, network, or runbook operations.

Do not infer Pro6000 from a generic request to run on a GPU. If the user names
only a generic remote GPU, use the applicable generic workflow or ask which
host they mean.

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

Authentication-file mutation is outside ordinary connection setup. Read
`references/auth-change-safety.md` before any change to account authorization,
SSH daemon authentication, SSH private/public key material, or known-host
verification entries.

## Yuli Workspace Contract

Read these server-side files before changing project paths:

```text
$HOME/Yuli/PROJECTS.yaml
$HOME/Yuli/WORKSPACE_MIGRATION.md
```

Canonical roots:

```text
CODE_ROOT       $HOME/Yuli/projects/<project>
PROJECT_DATA    /data/yuli/projects/<project>
DATASETS        /data/yuli/datasets
MODELS          /data/yuli/models
```

Read `references/storage-and-shared-assets.md` before moving project data,
datasets, models, caches, or checkpoints.

- `$HOME` is the `wml` account home. The code root uses uppercase `Yuli`.
- Do not use `$HOME/yuli` for project code.
- Project names use the canonical names in `PROJECTS.yaml`.
- Keep code and small configs in `CODE_ROOT`.
- Keep project environments, logs, cache, checkpoints, processed data, and run
  outputs in `PROJECT_DATA`.
- Shared downloadable datasets belong under `DATASETS/<dataset-id>/<revision>`.
- Shared public models belong under `MODELS/<model-id>/<revision>`.
- Treat published dataset and model versions as immutable and read-only.
- Legacy paths such as `/data/yuli/raw_data`, `/data/yuli/weights`,
  `/data/yuli/cvpr2`, and `/data/yuli/TierRank` are compatibility symlinks.
  Read them only when needed; do not use them for new writes or new manifests.
- `TPAMI_IPAD` is currently exposed as
  `/data/yuli/projects/TPAMI_IPAD -> ipad_tpami` because IPAD jobs are active.
  Do not rename the physical `ipad_tpami` directory while jobs use it.
- Never overwrite or delete another member's directory or an existing shared
  dataset/model version.
- Do not assume Pro6000 is connected to GitHub or that a local checkout can
  `git pull`. Treat Git metadata as local operational state.

## GPU And Environment

Read `references/gpu-and-runtime.md` before launching compute.

- All times use Perth time (`Australia/Perth`, UTC+8, no daylight saving).
- From 07:00 through next-day 01:00, only GPU0 and GPU1 may be used.
- From 01:00 through 06:59, GPU0-GPU3 may be used only from spare capacity.
- GPU2/3 tasks must stop by 06:50 and be gone before 07:00.
- Read `references/night-gpu-window.md` before any GPU2/3 use or overnight job.
- Resolve GPUs by UUID and check current memory, utilization, and processes.
- Leave at least 10-15% memory headroom for tasks already on a shared GPU.
- Do not fake occupancy, reserve an idle GPU, or run workloads merely to keep
  utilization high.
- Do not kill, renice, or interfere with another user's process.
- One heavy experiment per allocated GPU.
- Default to at most 24 CPU threads per task.
- Use `scripts/check_gpu_capacity.sh` before launch.
- Use `scripts/run_night_gpu.sh` for GPU2/3 work.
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
4. Run a tiny smoke task on an allowed GPU within its permitted time window.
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

- canonical code path and local revision when available;
- project data path;
- shared dataset IDs, revisions, manifests, and checksums;
- shared model IDs, revisions, manifests, and read-only paths;
- allowed GPU and UUID;
- GPU time window and wrapper when GPU2/3 is used;
- environment lock;
- smoke, formal run, logs, and result transfer.

Smoke success proves execution readiness only. It is not paper evidence.
