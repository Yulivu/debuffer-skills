# Pro6000 Remote Runbook

Authentication files are read-only by default. If SSH access fails or the host
appears locked out, stop and read `auth-change-safety.md`. Do not reboot or
reload SSH to recover access.

## Preflight

```bash
hostname
date "+%F %T %z"
whoami
python scripts/check_ssh_permissions.py --home "$HOME"
free -h
df -h /data/yuli "$HOME"
nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu \
  --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory \
  --format=csv
```

Check the Perth GPU window before selecting GPU2/3:

```bash
TZ=Australia/Perth date "+%F %T %Z"
```

Read `night-gpu-window.md` and use `scripts/run_night_gpu.sh` for GPU2/3 work.
GPU2/3 must be released before 07:00 Perth time.

Verify canonical workspace paths:

```bash
test -f "$HOME/Yuli/PROJECTS.yaml"
printf 'CODE_ROOT=%s\n' "$(readlink -f "$CODE_ROOT")"
printf 'PROJECT_DATA=%s\n' "$(readlink -f "$PROJECT_DATA")"
```

The resolved paths must match the canonical entries described in
`$HOME/Yuli/PROJECTS.yaml`. Do not redirect new outputs through a legacy
compatibility symlink.

Verify code revision:

```bash
cd "$CODE_ROOT"
git status --short
git rev-parse HEAD
```

Do not assume GitHub access. Do not pull, fetch, reset, rebase, or force push as
part of an experiment preflight. Treat the local checkout as the execution
revision and record it when available.

## Smoke

Run one tiny task with the selected GPU UUID and write output only under
`PROJECT_DATA/runs/smoke/<run-id>/`.

Check:

- process exits or reaches the expected step;
- log has no immediate error;
- output files are parseable;
- selected GPU UUID matches `CUDA_VISIBLE_DEVICES`;
- disk and memory remain safe.

## Long Run

Prefer `tmux`, or use `nohup` with a project log:

```bash
LOG="$PROJECT_DATA/logs/<run-id>.log"
nohup <exact-command> >"$LOG" 2>&1 &
PID=$!
```

Record PID, GPU UUID, Git commit, config, log, and output directory.

## Monitoring

```bash
ps -fp "$PID"
tail -n 100 "$LOG"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory \
  --format=csv
```

A live process is not proof of correct execution. Check metrics, error logs,
step count, output files, and the selected GPU.

## Stop

Stop only a PID confirmed to belong to the current project:

```bash
ps -fp "$PID"
kill -TERM "$PID"
```

Wait up to 60 seconds, then use `kill -KILL` only if the confirmed project PID
is still alive. Never use broad process-name kills.

Never stop the shared machine.

## Result Transfer

Collect only report or audit artifacts unless the user requests a larger raw
run transfer. Verify size, SHA-256, JSON parseability, row counts, and expected
file set after transfer.

Do not treat untransferred terminal output as evidence.
