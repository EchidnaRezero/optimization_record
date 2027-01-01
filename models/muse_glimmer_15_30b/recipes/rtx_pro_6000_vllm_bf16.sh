#!/usr/bin/env bash
# Verified RTX PRO 6000 Blackwell 96GB baseline recipe for meta-models/Muse-Glimmer-1.5-30B (BF16)
# Source run: experiments/muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/run.json
# Measured: math score=167/182 (91.76%), conc8_tok_per_s=177.3, peak_vram=77.96 GiB, kv_cache=20.79 GiB
set -euo pipefail

MODEL="${MODEL:-meta-models/Muse-Glimmer-1.5-30B}"
PORT="${PORT:-8000}"
MAX_MODEL_LEN="${MAX_MODEL_LEN:-131072}"
MAX_NUM_SEQS="${MAX_NUM_SEQS:-8}"

exec vllm serve "$MODEL" \
  --host 127.0.0.1 \
  --port "$PORT" \
  --max-model-len "$MAX_MODEL_LEN" \
  --max-num-seqs "$MAX_NUM_SEQS" \
  --kv-cache-dtype auto \
  --reasoning-parser muse \
  --enable-auto-tool-choice \
  --tool-call-parser muse
