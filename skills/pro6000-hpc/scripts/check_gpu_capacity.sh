#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "usage: $0 <required-mib> [gpu-list]" >&2
  echo "example: $0 24000 0,1" >&2
}

required=${1:-}
gpus=${2:-0,1}
margin=${PRO6000_GPU_HEADROOM_PCT:-15}
max_util=${PRO6000_GPU_MAX_UTIL:-90}

if ! [[ "$required" =~ ^[0-9]+$ ]]; then
  usage
  exit 2
fi
if ! [[ "$gpus" =~ ^[0-9]+(,[0-9]+)*$ ]]; then
  echo "invalid GPU list: $gpus" >&2
  exit 2
fi
case "$gpus" in
  0|1|0,1|1,0) ;;
  *)
    echo "only GPU0 and GPU1 are permitted" >&2
    exit 2
    ;;
esac
if (( margin < 10 || margin > 15 )); then
  echo "PRO6000_GPU_HEADROOM_PCT must be between 10 and 15" >&2
  exit 2
fi
if ! [[ "$max_util" =~ ^[0-9]+$ ]] || (( max_util < 1 || max_util > 100 )); then
  echo "PRO6000_GPU_MAX_UTIL must be between 1 and 100" >&2
  exit 2
fi
if ! command -v nvidia-smi >/dev/null 2>&1; then
  echo "nvidia-smi is required" >&2
  exit 2
fi

eligible=()
while IFS=',' read -r raw_index raw_used raw_total raw_util; do
  index=${raw_index//[[:space:]]/}
  used=${raw_used//[[:space:]]/}
  total=${raw_total//[[:space:]]/}
  util=${raw_util//[[:space:]]/}

  free=$((total - used))
  reserve=$(((total * margin + 99) / 100))
  safe=$((free - reserve))
  (( safe < 0 )) && safe=0

  if (( util >= max_util )); then
    printf 'GPU %s: free=%s MiB reserve=%s MiB usable=%s MiB util=%s%% -> BUSY\n' \
      "$index" "$free" "$reserve" "$safe" "$util"
  elif (( safe >= required )); then
    printf 'GPU %s: free=%s MiB reserve=%s MiB usable=%s MiB util=%s%% -> OK\n' \
      "$index" "$free" "$reserve" "$safe" "$util"
    eligible+=("$index")
  else
    printf 'GPU %s: free=%s MiB reserve=%s MiB usable=%s MiB util=%s%% -> INSUFFICIENT\n' \
      "$index" "$free" "$reserve" "$safe" "$util"
  fi
done < <(
  nvidia-smi --id="$gpus" \
    --query-gpu=index,memory.used,memory.total,utilization.gpu \
    --format=csv,noheader,nounits
)

if (( ${#eligible[@]} == 0 )); then
  echo "No selected GPU satisfies the request." >&2
  exit 1
fi

printf 'Eligible GPUs: %s\n' "$(IFS=,; echo "${eligible[*]}")"
