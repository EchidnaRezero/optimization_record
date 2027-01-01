#!/usr/bin/env bash
# Verified L4 24GB champion recipe for Comfy-Org/Krea-2 (FP8 scaled safetensors)
# Source run: experiments/krea2-raw-fp8__l4__2026-11/raw/r05_fix_full_safe_ec25/run.json
# Measured: s_per_img=61.6s (2.87x vs SDPA baseline), peak_vram=13.43 GiB, PSNR=27.16 dB
# Note: fp16_accumulation is intentionally omitted (causes grain/edge artifacts on Krea-2).
# Workflow settings: 32 steps, seed=42, sampler=euler/simple, EasyCache(threshold=0.20, start=0.25).
set -euo pipefail

COMFY_DIR="${COMFY_DIR:-/workspace/ComfyUI}"
PORT="${PORT:-8188}"

cd "$COMFY_DIR"
exec python main.py \
  --listen 127.0.0.1 \
  --port "$PORT" \
  --use-ck-attention \
  --fast cublas_ops fp8_matrix_mult autotune
