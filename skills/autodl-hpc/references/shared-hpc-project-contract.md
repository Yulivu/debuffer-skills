# Shared HPC Project Contract

HPC-CONTRACT-GUIDE-VERSION: 2026-10-18-v2

Use this guide when a project runs on a shared SSH-accessible GPU/HPC machine,
including an advisor-provided server without Slurm. The project contract records
machine facts and local policy; this guide defines the reusable safety workflow.

## Precedence

Apply rules in this order:

1. The machine owner's explicit policy and the user's latest instruction.
2. The instantiated project contract in `docs/runbooks/HPC_PROJECT_CONTRACT.md`.
3. The general workflow in this skill.

If rules conflict, apply the stricter safety boundary. Never infer a host,
credential, path, GPU ID, scheduler, process owner, or available capability.

## Project Contract Fields

Instantiate every field from
`assets/HPC_PROJECT_CONTRACT.template.md`:

- project slug, local repo, remote code, branch, and GitHub remote;
- remote data, environment, run, checkpoint, log, cache, and secret roots;
- SSH method and credential owner;
- scheduler/container availability;
- GPU model/count, CPU count, host RAM, filesystems, and quotas;
- account-wide and project-wide concurrency budgets;
- allowed read, write, download, training, and shutdown scopes;
- smoke, formal-run, transfer, and evidence-audit entrypoints.

Do not write a contract with unresolved placeholders before remote work starts.

Prefer a user-managed SSH alias over duplicating host, port, user, and key-path
details in the repository. Record only the alias name in committed project docs.
The private key and full SSH config stay outside the repository. If offline
verification is needed, use `ssh -G <alias>` to inspect effective configuration
without connecting or printing key contents.

## Authorization Tiers

Use three tiers:

1. **Read-only inspection**: commands such as `git status`, `nvidia-smi`, `ps`,
   `free`, and `df`. Allowed without a second approval only when the contract
   explicitly permits it. Do not print credentials or private data.
2. **Controlled writes**: bootstrap, package installation, Git clone/pull,
   dataset or model download, data staging, smoke tests, and process cleanup.
   Present the exact command block, affected paths, expected resources, and
   rollback/stop condition before execution.
3. **Formal execution**: training, full evaluation, long preprocessing, or a
   multi-job batch. Require approval naming the experiment, commit, GPU UUIDs,
   CPU/RAM envelope, output path, and maximum runtime. A prior approval of setup
   or smoke does not authorize formal execution.

Deletion, shutdown, reboot, global configuration changes, and killing processes
always need a separate explicit action even when other remote work is approved.

## Shared-Machine Safety

- Never power off or reboot a shared machine without the owner's direct request.
- Restrict writes to project code/data roots named in the contract.
- Never modify system Python, CUDA, `/etc`, shell startup files, or another
  project's directories.
- Do not read or write another project's data unless the user grants an
  explicit exception.
- Do not use `pkill`, `killall`, fuzzy process matching, or a PID copied from an
  older run.

Before stopping a job, verify all of:

```text
PID file belongs to this project
process user matches the contract
command line/entrypoint matches the recorded command
working directory or environment identifies this project
```

Send `TERM` first. Use `KILL` on the same verified PID only after a bounded grace
period. Record the stop reason, timestamp, and final process state.

## Resource Budget

Record both account-wide and project-wide limits. A practical shared default is:

- account-wide GPU, CPU, and RAM values come from the machine owner;
- one heavy training job uses one GPU by default;
- two-GPU DDP, concurrent training/evaluation, or any batch mode is separately
  approved;
- a single heavy job leaves headroom below the account-wide RAM ceiling for the
  OS, shell, monitoring, and other users;
- DataLoader workers, preprocessing children, and asynchronous loaders count
  toward the CPU budget.

Before launch, inspect GPU memory/utilization and compute processes. Select GPUs
with no unrelated compute process and record stable GPU UUIDs. Immediately after
launch, verify the process landed on the intended GPUs and stays below the
declared CPU/RAM envelope.

Set at least:

```bash
export CUDA_VISIBLE_DEVICES=<GPU_UUID_OR_INDEX_PER_CONTRACT>
export OMP_NUM_THREADS=<THREADS>
export MKL_NUM_THREADS=<THREADS>
```

Do not assume environment variables alone enforce host RAM. Monitor the process
group and stop the task if it exceeds the approved budget.

## Storage And Cache Isolation

Use the contract's code and data roots. Keep generated artifacts off small home
or system filesystems.

When the machine uses `uv`, place all large state under the project data root:

```bash
export UV_CACHE_DIR=<REMOTE_DATA>/cache/uv
export UV_PYTHON_INSTALL_DIR=<REMOTE_DATA>/python
export UV_PROJECT_ENVIRONMENT=<REMOTE_ENV>/<project_env>
export HF_HOME=<REMOTE_DATA>/cache/huggingface
export TORCH_HOME=<REMOTE_DATA>/cache/torch
export XDG_CACHE_HOME=<REMOTE_DATA>/cache/xdg
```

Pin the tool and Python versions. Run `uv sync --frozen` or the contract's
equivalent when a lock file exists.

Use a server-generated, read-only GitHub Deploy Key for a private repository.
Keep it under the project secret root with mode `600`; never copy a local private
key to the server and never print private-key contents.

## Network And Data

Check connectivity and expected transfer size before downloading. New datasets,
model weights, and mirror endpoints require explicit approval and must be
recorded in the data manifest with source, revision, size, checksums, and target
path.

Do not mix mirror artifacts with official claims. Reject downloads that cannot
be revision- or checksum-verified when reproducibility matters.

## Required Workflow

1. Run local tests, static checks, and a suite dry-run.
2. Commit and push a clean code revision.
3. On the server, fetch with `git pull --ff-only`; never hand-edit formal code.
4. Run read-only machine preflight and verify the project contract.
5. Create or validate the project-local environment under the data root.
6. Run a bounded smoke test that writes only to the raw-run path.
7. Audit logs, exit status, row counts, checksums, and GPU/resource usage.
8. Obtain separate approval for the exact formal suite and output path.
9. Launch detached with independent log and PID files plus run metadata.
10. Audit raw outputs remotely before transferring only the necessary files.
11. Re-audit locally before promoting anything into curated results.

Smoke tests validate engineering readiness only. They are not paper evidence.

## Launch Record

Each long job must record:

```text
project, experiment id, code commit
exact command and environment
GPU UUIDs, CPU thread limit, RAM budget
PID and process start time
stdout/stderr log paths
raw output and checkpoint paths
expected duration and stop conditions
```

Stop conditions should include resource overrun, missing input, disk pressure,
non-finite loss, repeated OOM, unexpected owner conflict, and stale progress.

## Result Transfer And Evidence

- Keep raw remote outputs in the raw-run hierarchy.
- Transfer logs and compact result JSON first; avoid downloading weights or
  caches unless required.
- Preserve relative run paths locally.
- Audit completion markers, anomaly fields, row counts, and hashes before
  summarizing.
- Never copy unreviewed raw outputs directly into curated result directories.

## Definition Of Ready

A machine is ready only when:

- the contract has no unresolved placeholders;
- SSH and Git access work with the approved credential method;
- GPU, CPU, RAM, storage, and concurrency budgets are verifiable;
- the project environment is isolated under the approved data root;
- preflight and smoke pass on the actual target machine;
- logs, PID, output, and audit paths are writable and project-scoped.

## Definition Of Done

A remote run is done only when:

- the process has exited and its PID is no longer active;
- the exit code and log tail show the expected success or failure sentinel;
- required outputs exist and pass the project audit;
- resource usage stayed within the approved envelope;
- run metadata and evidence paths are recorded;
- unnecessary processes are stopped without touching other users' work.

Unless the machine owner explicitly asks, do not shut down the machine.
