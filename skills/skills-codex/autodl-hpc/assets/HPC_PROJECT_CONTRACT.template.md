# HPC Project Contract

HPC-POLICY-VERSION: <YYYY-MM-DD-version>

- PROJECT: `<PROJECT_SLUG>`
- LOCAL_REPO: `<LOCAL_ABSOLUTE_PATH>`
- GITHUB_REMOTE: `<GITHUB_SSH_URL>`
- BRANCH: `<BRANCH>`
- REMOTE_CODE: `<REMOTE_CODE_ROOT>/<PROJECT_SLUG>`
- REMOTE_DATA: `<REMOTE_DATA_ROOT>/<PROJECT_SLUG>`
- REMOTE_ENV: `<REMOTE_DATA>/envs`
- REMOTE_RUNS: `<REMOTE_DATA>/runs`
- REMOTE_CKPTS: `<REMOTE_DATA>/checkpoints`
- REMOTE_LOGS: `<REMOTE_DATA>/logs`
- REMOTE_CACHE: `<REMOTE_DATA>/cache`
- REMOTE_SECRETS: `<REMOTE_DATA>/secrets`

## Instruction Precedence

For SSH, HPC, GPU, environment, training, or transfer work:

1. Follow the machine owner's policy and the user's latest instruction.
2. Follow this machine-specific project contract.
3. Use the `autodl-hpc` skill for the general workflow.

Machine-specific host, path, GPU, scheduler, and resource values override generic
provider defaults. If rules conflict, apply the stricter safety rule. Never infer
a path, GPU ID, credential, process owner, or capability.

## Access

- SSH method: `<ALIAS_OR_COMMAND_TEMPLATE>`
- Login credential owner: `<USER_OR_KEY_OWNER>`
- Server GitHub credential: server-generated read-only Deploy Key
- Private-key rule: never print, upload, commit, copy to the server, or place in a
  runbook
- Allowed write roots: `<REMOTE_CODE>` and `<REMOTE_DATA>` only
- Forbidden paths/projects: `<DO_NOT_TOUCH_PATHS>`

SSH read-only inspection is allowed: `<yes|no>`.

Prefer recording only a user-managed SSH alias in this file. Keep the actual
`IdentityFile`, private key, host, and port in the user's private SSH
configuration when policy permits. Use `ssh -G <alias>` for offline resolution
checks without connecting.

## Machine Facts

- Host alias/name: `<HOST>`
- User: `<REMOTE_USER>`
- OS: `<OS>`
- Scheduler: `<NONE|SLURM|OTHER>`
- Containers: `<NONE|DOCKER|SINGULARITY|OTHER>`
- CPU: `<LOGICAL_CPU_COUNT>`
- Host RAM: `<HOST_RAM>`
- GPUs: `<GPU_MODEL_X_COUNT_AND_VRAM>`
- CUDA/driver: `<CUDA_AND_DRIVER>`
- Home quota: `<HOME_QUOTA>`
- Large filesystem: `<DATA_FILESYSTEM_AND_QUOTA>`
- Network access: `<ALLOWED_DESTINATIONS>`

## Resource Budget

Account-wide limits:

- active GPUs: `<= <ACCOUNT_GPU_LIMIT>`
- logical CPU threads: `<= <ACCOUNT_CPU_LIMIT>`
- host RAM: `<= <ACCOUNT_RAM_LIMIT>`
- disk reserve: `>= <MIN_FREE_DISK>`

Project defaults:

- one heavy training job uses `<DEFAULT_GPUS>` GPU(s);
- one heavy job uses `<= <PROJECT_CPU_LIMIT>` threads;
- one heavy job uses `<= <PROJECT_RAM_LIMIT>` host RAM;
- concurrent jobs: `<ALLOWED_CONCURRENCY>`
- GPU selection: idle GPU with no unrelated compute process; record GPU UUIDs;
- two-GPU DDP, batches, and concurrent heavy jobs require separate approval.

Set per job:

```bash
export CUDA_VISIBLE_DEVICES=<GPU_IDS_OR_UUIDS>
export OMP_NUM_THREADS=<THREADS>
export MKL_NUM_THREADS=<THREADS>
```

## Environment And Storage

- Environment manager: `<UV|CONDA|VENV|OTHER>`
- Lock file: `<LOCK_FILE>`
- Python version: `<PYTHON_VERSION>`
- Environment root: `<REMOTE_ENV>`
- Cache root: `<REMOTE_CACHE>`
- Never install shared packages or create large caches under `<SMALL_HOME>`.

If using `uv`:

```bash
export UV_CACHE_DIR=<REMOTE_CACHE>/uv
export UV_PYTHON_INSTALL_DIR=<REMOTE_DATA>/python
export UV_PROJECT_ENVIRONMENT=<REMOTE_ENV>/<ENV_NAME>
export HF_HOME=<REMOTE_CACHE>/huggingface
export TORCH_HOME=<REMOTE_CACHE>/torch
export XDG_CACHE_HOME=<REMOTE_CACHE>/xdg
```

## Data And Downloads

- Data manifest: `<DATA_MANIFEST_PATH>`
- Downloaded datasets/models require approval: `<yes>`
- Record source, revision, size, checksum, license, and target path.
- Do not read or write another project's data without explicit approval.
- Do not use an unapproved mirror or mix mirror artifacts with official claims.

## Authorization Gates

Read-only inspection: `<allowed command classes>`.

Controlled writes require an exact command block:

- environment bootstrap and package installation;
- Git clone/pull and data staging;
- model/dataset download;
- smoke test and process cleanup.

Formal execution requires a separate approval containing:

- experiment id and code commit;
- exact command and output path;
- GPU UUIDs and CPU/RAM envelope;
- expected runtime and stop conditions.

Deletion, reboot, shutdown, global configuration changes, and killing a process
always require a separate explicit request.

## Required Workflow

1. Local tests and suite dry-run pass.
2. Local commit and push are complete.
3. Server clone/pull uses the approved GitHub remote.
4. Read-only preflight verifies machine state and project paths.
5. Environment setup stays under the approved data root.
6. Smoke writes only to `<REMOTE_RUNS>/smoke/`.
7. Smoke logs, exit status, row counts, and resource use are audited.
8. Exact formal suite receives separate approval.
9. Long jobs launch detached with logs, PID, metadata, and GPU UUIDs.
10. Remote raw outputs are audited before selective transfer.
11. Local audit precedes promotion into curated results.

## Job Lifecycle

Record:

```text
run id, commit, command, environment
GPU UUIDs, CPU limit, RAM budget
PID, start time, log paths
raw output/checkpoint paths
expected duration and stop conditions
```

Stop only a PID verified to belong to this project:

```bash
PID_FILE=<REMOTE_LOGS>/<RUN_ID>.pid
kill -TERM "$(cat "$PID_FILE")"
```

Never use `pkill`, `killall`, broad process-name matching, or stop a process with
uncertain ownership.

## Shared-Machine Safety

- This machine is shared: `<yes|no>`.
- Reboot/shutdown allowed by agent: `<no unless owner explicitly requests it>`.
- Do not modify system files, global CUDA, system Python, shell startup files, or
  scheduler configuration.
- Do not exceed the account-wide resource sum.
- If another project's process appears on a selected GPU, choose another GPU or
  stop before launch.

## Result Transfer And Evidence

- Raw remote output: `<REMOTE_RUNS>/<BLOCK>/<RUN_ID>`
- Local raw destination: `<LOCAL_REPO>/experiments/runs/<BLOCK>/<RUN_ID>`
- Curated result destination: `<LOCAL_REPO>/results/<BLOCK>/`
- Transfer compact logs and results first; avoid weights/caches unless needed.
- Never promote unreviewed outputs into curated results.

## Definition Of Done

- process exited and PID is inactive;
- success/failure sentinel and exit code are recorded;
- required outputs pass the project audit;
- resource use stayed within the approved envelope;
- run metadata and evidence paths are recorded;
- no unrelated processes were touched;
- machine shutdown was not performed unless explicitly requested.
