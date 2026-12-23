# Krea 2 — Issues

## ISSUE-005: Raw FP8 `--fast fp16_accumulation` 고주파 그레인 및 우측 환각 아티팩트 (2026-11-26, Resolved)
- **증상**: `--use-ck-attention` + 전체 `--fast` 조합 시 스텝당 시간 증가(`2.035 → 2.138 s/fwd`), PSNR `23.01 dB` 급락, `HF Ratio 1.068`, 우측 가장자리 환각 아티팩트 발생.
- **원인**: `--fast fp16_accumulation`이 `PRIORITIZE_FP16=True`를 켜면서 `Krea2`의 `compute_dtype`을 BF16 → FP16으로 강제 전환 → 동적 FP8 양자화 추가 clamp 경로 + FP16 10-bit 누적이 INT8 attention(`--use-ck-attention`)과 중첩되어 품질 붕괴.
- **해결**: `--fast`에서 `fp16_accumulation`만 제외(`cublas_ops`, `fp8_matrix_mult`, `autotune`만 유지) + 필요 시 `EasyCache(threshold=0.20, start=0.25)` 조합 (`61.60s`, `2.87×`, PSNR `27.16 dB`).

## L4 24GB FP8 + LoRA VRAM 초과
- `Krea 2 Turbo FP8 + 4-step LoRA` 조합 시 L4 `22.03 GiB` 가용 한도 초과 위험 → INT4(`W4A4`, `~9.63 GB VRAM`) 또는 오프로드 고려.
