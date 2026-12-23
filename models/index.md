# Model Optimization Catalog

> 이 문서는 `uv run optrec sync`로 SQLite 인덱스(`models` + `runs`)에서 자동 생성됩니다. 직접 편집하지 말고 각 모델 폴더의 `meta.json`과 `experiments/`를 갱신하세요.

## DIT

| 모델 | 태그 | 모드 | 상태 | 실측 GPU (건수) | 요약 | 바로가기 |
| --- | --- | --- | --- | --- | --- | --- |
| `anima` | `dit`, `anime`, `t2i` | inference | `analyzed` | — | Colab L4 24GB BF16 baseline 25.4s · EasyCache 14.0-15.3s (1.66-1.81x) · INT8 ConvRot 3.89GB · Turbo v1.1 5.99s (4.30x) | [overview](anima/overview.md) · [info](anima/model_info.md) · [issues](anima/issues.md) |
| `krea2` | `dit`, `t2i`, `comfyui` | inference | `analyzed` | NVIDIA L4 24GB (5) | L4 24GB Raw FP8: ck + safe --fast + EasyCache(0.20, s=0.25) -> 61.6s (2.87x, 13.43 GB) | [overview](krea2/overview.md) · [info](krea2/model_info.md) · [issues](krea2/issues.md) |
| `moss_image` | `dit`, `t2i`, `comfyui` | inference, train | `analyzed` | NVIDIA L4 24GB (4) | L4 24GB ComfyUI INT8+cu130+no-dynamic-vram (~28.5–31s, 5.86 GiB, 6~7.5x 개선) | [overview](moss_image/overview.md) · [info](moss_image/model_info.md) · [issues](moss_image/issues.md) |

## SLM

| 모델 | 태그 | 모드 | 상태 | 실측 GPU (건수) | 요약 | 바로가기 |
| --- | --- | --- | --- | --- | --- | --- |
| `muse_glimmer_15_30b` | `slm`, `reasoning` | inference | `analyzed` | Colab G4 (NVIDIA RTX PRO 6000 Blackwell 96GB) (1) | G4 96GB BF16 vLLM (conc=8 177.3 tok/s, 79.8 GiB, 수학 26문항 167/182) | [overview](muse_glimmer_15_30b/overview.md) · [info](muse_glimmer_15_30b/model_info.md) · [issues](muse_glimmer_15_30b/issues.md) |
| `qwen35_9b` | `slm`, `hybrid-attention` | inference | `unverified_ref` | — | 스펙 및 로딩/하이브리드 어텐션 이슈 정리 완료 (단독 서빙 실측 대기) | [overview](qwen35_9b/overview.md) · [info](qwen35_9b/model_info.md) · [issues](qwen35_9b/issues.md) |
| `qwen4_35b_a3b` | `slm`, `vlm`, `moe`, `reasoning` | inference | `analyzed` | Colab G4 (NVIDIA RTX PRO 6000 Blackwell 96GB), NVIDIA RTX PRO 6000 Blackwell Server Edition (3) | G4 96GB FP8+nvfp4 KV (conc=8 559.2 tok/s, 87.7 GiB) · BF16 (88.2 GiB, KV 18.6 GiB) | [overview](qwen4_35b_a3b/overview.md) · [info](qwen4_35b_a3b/model_info.md) · [issues](qwen4_35b_a3b/issues.md) |
