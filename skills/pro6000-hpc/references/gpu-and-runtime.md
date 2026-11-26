# GPU And Runtime Rules

## Timed Allowed GPUs

All times use Perth time (`Australia/Perth`, UTC+8, no daylight saving).

| Time | Allowed GPUs |
|---|---|
| 07:00 through next-day 01:00 | GPU0 and GPU1 only |
| 01:00 through 06:59 | GPU0-GPU3 from remaining capacity |

GPU2/3 work must stop by 06:50 and be fully released before 07:00.

All GPUs are shared during their windows. Do not use memory or utilization
already needed by another task, and do not leave dummy allocations, idle
notebooks, empty loops, or reserving processes on any GPU.

For GPU2/3 or overnight work, read `night-gpu-window.md` and use
`scripts/run_night_gpu.sh`. Use `scripts/check_gpu_capacity.sh` before any
launch.

Inspect:

```bash
nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu \
  --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory \
  --format=csv
```

Resolve the selected UUID instead of relying only on the index:

```bash
GPU_UUID=$(nvidia-smi --query-gpu=index,uuid --format=csv,noheader \
  | awk -F', ' '$1 == 0 || $1 == 1 {print $2}' | head -n 1)
export CUDA_VISIBLE_DEVICES="$GPU_UUID"
```

Before launch, verify the selected GPU has spare memory and utilization. Leave
at least 10-15% of total memory as headroom for existing processes. If another
job is already intensive, choose another permitted GPU or delay the task. Never
kill or renice another user's process.

## CPU

Default to at most 24 threads:

```bash
export OMP_NUM_THREADS=24
export MKL_NUM_THREADS=24
export OPENBLAS_NUM_THREADS=24
export NUMEXPR_NUM_THREADS=24
```

Use fewer threads when the task is small or the machine is busy.

## Project Environment

```bash
export UV_CACHE_DIR="$PROJECT_DATA/cache/uv"
export UV_PYTHON_INSTALL_DIR="$PROJECT_DATA/python"
export UV_PROJECT_ENVIRONMENT="$PROJECT_DATA/envs/<project>"
export HF_HOME="$PROJECT_DATA/cache/huggingface"
export TORCH_HOME="$PROJECT_DATA/cache/torch"
export XDG_CACHE_HOME="$PROJECT_DATA/cache/xdg"
```

Use the project environment, not system Python. Record Python, CUDA, PyTorch,
Transformers, and lockfile versions.

Do not run `sudo`, replace system packages, or modify the driver.
