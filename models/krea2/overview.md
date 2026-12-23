# Krea 2 — Overview

> 상세 구동 스펙·외부 웨이트 출처: [model_info.md](model_info.md) · 트러블슈팅: [issues.md](issues.md)

## GPU별 검증된 실행 조합

| GPU | 상태 | 엔진 · 기법 조합 | Peak VRAM | 속도 | 품질 | 레시피 | 실험 HTML |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Colab L4 (24GB)** | `analyzed` | `ComfyUI` + `krea2_raw_fp8_scaled` + `--use-ck-attention` + safe `--fast` (`cublas_ops`, `fp8_matrix_mult`, `autotune`) + `EasyCache(0.20, s=0.25)` | `13.43 GB` (`13,752 MiB`) | **61.60 s** (`2.87×` vs 176.57s baseline) | PSNR `27.16 dB`, HF Ratio `0.917` | *(워크플로우 정리 예정)* | [report.html](../../experiments/krea2-raw-fp8__l4__2026-11/report.html) |
| **Colab L4 (24GB)** | `analyzed` | `ComfyUI` + `krea2_raw_fp8_scaled` + `--use-ck-attention` + safe `--fast` *(캐싱 없음, 고충실도)* | `13.43 GB` (`13,752 MiB`) | `135.93 s` (`1.30×`) | PSNR `29.90 dB`, HF Ratio `1.002` | *(워크플로우 정리 예정)* | [report.html](../../experiments/krea2-raw-fp8__l4__2026-11/report.html) |

## 바로 쓰는 핵심 주의사항

1. **`--fast fp16_accumulation` 절대 금지**: `PRIORITIZE_FP16=True`가 `compute_dtype`을 BF16 → FP16으로 강제 전환해 속도가 오히려 느려지고(`2.104 → 2.222 s/fwd`) PSNR 급락(`26.90 dB`)·그레인·우측 환각 아티팩트(`23.01 dB`) 발생.
2. **L4 24GB에서 `Krea 2 Turbo FP8 + 4-step LoRA`** 조합은 `22.03 GiB` 초과 OOM 주의.
