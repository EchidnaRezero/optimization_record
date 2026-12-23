#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
case "${1:-}" in
  original) model=Qwen/Qwen4-35B-A3B-FP8 ;;
  uncensored) model=benthecarman/Qwen4-35B-A3B-uncensored-FP8 ;;
  *) echo "Usage: bash scripts/start_vllm_colab.sh original|uncensored [serve|batch|chat] [options]" >&2; exit 2 ;;
esac
variant=$1
shift
task=serve
if (( $# )); then task=$1; shift; fi
case "$task" in serve|batch|chat) ;; *) exit 2 ;; esac

# Apply the smaller of the host and notebook cgroup budgets.
available=$(awk '/^MemAvailable:/ {printf "%.0f", $2*1024}' /proc/meminfo)
for pair in "memory.max memory.current" "memory/memory.limit_in_bytes memory/memory.usage_in_bytes"; do
  read -r cap usage <<< "$pair"
  if [[ -r /sys/fs/cgroup/$cap && -r /sys/fs/cgroup/$usage ]]; then
    limit=$(cat "/sys/fs/cgroup/$cap")
    if [[ $limit =~ ^[0-9]+$ ]]; then
      room=$((limit - $(cat "/sys/fs/cgroup/$usage")))
      if (( room < available )); then available=$room; fi
    fi
  fi
done
echo "Available host memory: $available bytes"
if (( available < 25000000000 )); then echo "Need 25 GB available RAM" >&2; exit 1; fi
nvidia-smi --query-gpu=name,compute_cap,memory.free --format=csv
command -v vllm >/dev/null || { echo "Qwen4-compatible vLLM required" >&2; exit 1; }
df -h .
mkdir -p runs
python -m pip list > "runs/$variant-packages.txt"
cmd=(vllm serve "$model" --host 127.0.0.1 --port 8000
     --max-model-len 65536 --max-num-seqs 1 --gpu-memory-utilization 0.90
     --reasoning-parser qwen4 --generation-config vllm --seed 42
     --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8
     --disable-flashinfer-autotune --no-enable-prefix-caching)
if [[ $task == serve ]]; then exec "${cmd[@]}"; fi
if curl -fsS --max-time 2 http://127.0.0.1:8000/health >/dev/null 2>&1; then
  echo "Port 8000 already in use" >&2; exit 1
fi
log="runs/$variant-vllm.log"
"${cmd[@]}" >"$log" 2>&1 &
pid=$!
cleanup() {
  kill -TERM "$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM
echo "Waiting for $model ($log)"
until curl -fsS --max-time 3 http://127.0.0.1:8000/health >/dev/null 2>&1; do
  if ! kill -0 "$pid" 2>/dev/null || (( SECONDS > 3600 )); then
    tail -40 "$log" >&2; exit 1
  fi
  sleep 5
done
if [[ $task == batch ]]; then
  python scripts/batch_eval.py --model "$model" --tag "$variant" "$@"
else
  python scripts/chat_ui.py --model "$model" "$@"
fi
