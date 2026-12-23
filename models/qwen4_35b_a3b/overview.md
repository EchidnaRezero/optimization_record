# Qwen4-35B-A3B — Overview

> 상세 구동 스펙: [model_info.md](model_info.md) · 참고 벤치마크: [benchmarks_ref.md](benchmarks_ref.md) · 아키텍처: [architecture.svg](architecture.svg) · 트러블슈팅: [issues.md](issues.md)

## GPU별 검증된 실행 조합

| GPU | 상태 | 변형 · 엔진 · 기법 조합 | Peak VRAM | 속도 | 품질 | 레시피 | 실험 HTML |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Colab G4 / RTX PRO 6000 Blackwell (96GB)** | `analyzed` | **원본 FP8** (`Qwen/Qwen4-35B-A3B-FP8`) · `vLLM` (`0.36.0rc1.dev479`) + `nvfp4` KV + `fp8` indexer KV + `1M` ctx + `max_num_seqs=8` | `87,653 MiB` (KV `46.7 GiB`) | 단일 `155.9 tok/s` / `conc=8` **`559.2 tok/s`** (12/17 img `171.3 tok/s`) | 캡션 JSON 100%·거절 0%·92.0점 / 수학 26문항 156/182 (85.71%) | [rtx_pro_6000_vllm_nvfp4.sh](recipes/rtx_pro_6000_vllm_nvfp4.sh) | [병목 실측](../../experiments/qwen4-35b-a3b__rtx-pro-6000__2026-12/report.html) · [Muse 대조](../../experiments/qwen4-vs-muse__vllm-math26__2026-12/report.html) |
| **Colab G4 / RTX PRO 6000 Blackwell (96GB)** | `verified_run` | **원본 BF16** (`Qwen/Qwen4-35B-A3B`) · `vLLM` + `nvfp4` KV + `--gpu-memory-utilization 0.92` + `max_num_seqs=8` | `88.2 / 97.9 GiB` (KV `18.61 GiB`, 1M `3.00×`) | *(KMO 8병렬 구동 확인)* | — | — | [병목 실측](../../experiments/qwen4-35b-a3b__rtx-pro-6000__2026-12/report.html) |
| **RTX PRO 6000 Blackwell (96GB)** | `verified_run` | **무검열 FP8** (`slugger2333/Qwen4-35B-A3B-FP8-Abliterated`) · 동일 `vLLM` 플래그 (`uncensored` 인자) | 동일 계열 | 동일 계열 | 수학 대조 3/3 검증 통과 | [rtx_pro_6000_vllm_nvfp4.sh](recipes/rtx_pro_6000_vllm_nvfp4.sh) | — |

## 바로 쓰는 핵심 주의사항

1. `--trust-remote-code`와 `--reasoning-parser qwen4` 필수; `--max-model-len`이나 `max_tokens`에 임의 상한을 걸면 추론 문항이 `finish_reason=length`로 잘림.
2. FlashInfer JIT 캐시를 영구 볼륨(`FLASHINFER_WORKSPACE_BASE=/workspace/.cache/flashinfer`)으로 지정하지 않으면 Pod 재시작 시 ~120초 재컴파일 반복.
3. `temperature=0` 고정 시 어려운 수학 문항이 무한 탐색 루프에 빠질 수 있으므로 공식 `generation_config.json`(`temperature=1.0, top_p=0.95, top_k=20`) 우선 확인.
