# Night GPU Window And Wrappers

## Time Contract

Use Perth time (`Australia/Perth`, UTC+8, no daylight saving):

- 07:00 through next-day 01:00: only GPU 0 and GPU 1.
- 01:00 through 06:59: GPU 0, 1, 2, and 3 are permitted only through spare
  capacity.
- GPU 2/3 work should stop by 06:50 and must be gone before 07:00.
- Do not launch a new night task with less than 10 minutes remaining.

All GPUs remain shared. A GPU being in the night window does not authorize
using memory, utilization, CPU, or I/O already used by another task.

## Capacity Check

Before launch:

```bash
nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu \
  --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory \
  --format=csv
```

Use `scripts/check_gpu_capacity.sh <required-mib> <gpu-list>`. It reserves 15%
of total memory by default and rejects highly utilized GPUs.

```bash
bash scripts/check_gpu_capacity.sh 24000 2,3
```

The wrapper is advisory; inspect the listed processes and decide whether the
remaining utilization can safely accommodate the task.

## Night Wrapper

Use:

```bash
PRO6000_NIGHT_GPUS=2,3 bash scripts/run_night_gpu.sh python train.py ...
```

The wrapper:

- exports `TZ=Australia/Perth`;
- permits only GPU 2 and/or 3;
- exposes only the selected physical GPUs through `CUDA_VISIBLE_DEVICES`;
- sends `SIGTERM` at 06:50 and `SIGKILL` at 06:52;
- applies `nice -n 10`.

The wrapper process itself does not use GPU memory. The process tree is:

```text
shell -> run_night_gpu.sh -> timeout -> nice -> training command
```

After the wrapper exits, verify:

```bash
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory \
  --format=csv
```

Do not leave Python workers, data loaders, Jupyter kernels, or interactive
processes on GPU 2/3 after 07:00.

## Memory Fraction

Do not hard-code a fraction of total memory without checking current usage.
When using one visible GPU, derive a safe cap from the remaining memory:

```python
import torch

free_bytes, total_bytes = torch.cuda.mem_get_info(0)
reserve = int(total_bytes * 0.15)
budget = max(0, free_bytes - reserve)
torch.cuda.set_per_process_memory_fraction(budget / total_bytes, 0)
```

The reserve protects tasks already running on the shared GPU. For multiple
GPUs, set a cap separately for each logical device.

## Shutdown Handling

Training code should handle `SIGTERM` and checkpoint promptly:

```python
import signal
import sys

def handle_term(signum, frame):
    save_checkpoint()
    sys.exit(0)

signal.signal(signal.SIGTERM, handle_term)
```

Checkpoint writes must be atomic enough for the project’s recovery policy.
Never stop another user’s process or use broad process-name kills.

## CPU And I/O

- Use `nice -n 10` for shared-host batch work.
- Keep dataloader workers and thread settings modest.
- Do not use dummy CUDA allocations, empty loops, or idle notebooks to reserve
  GPUs.
- Stop immediately if the task causes another process to OOM or materially
  slow down.
