#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "usage: $0 <command> [args...]" >&2
  echo "optional: PRO6000_NIGHT_GPUS=2,3 $0 <command> [args...]" >&2
}

if (( $# == 0 )); then
  usage
  exit 2
fi

export TZ=Australia/Perth

gpus=${PRO6000_NIGHT_GPUS:-2,3}
case "$gpus" in
  2|3|2,3|3,2) ;;
  *)
    echo "night wrapper only permits GPU 2 and/or 3, got: $gpus" >&2
    exit 2
    ;;
esac

hour=$(date +%-H)
if (( hour < 1 || hour >= 7 )); then
  echo "current Perth time is $(date +%H:%M); GPU 2/3 uses require 01:00-07:00" >&2
  exit 1
fi

if ! command -v timeout >/dev/null 2>&1; then
  echo "GNU timeout is required" >&2
  exit 2
fi

now=$(date +%s)
stop=$(date -d "today 06:50" +%s)
budget=$((stop - now))
if (( budget < 600 )); then
  echo "less than 10 minutes remain before the 06:50 Perth stop time" >&2
  exit 1
fi

echo "Perth night window active. GPUs=$gpus"
echo "TERM at $(date -d "@$stop" +%H:%M), KILL after 120 seconds."

CUDA_VISIBLE_DEVICES="$gpus" \
  timeout --signal=TERM --kill-after=120 "$budget" \
  nice -n 10 "$@"

echo "Night task ended. Verify that your processes have left GPU 2/3."
