# `--fast fp16_accumulation` (`precision` / `custom_kernel`)

- **카테고리**: `other` (ComfyUI `--fast fp16_accumulation`, `PerformanceFeature.Fp16Accumulation`)
- **검증 환경**: Colab NVIDIA L4 (24 GB, `sm_89`, `PyTorch 2.14.1+cu130`, `comfy-kitchen 0.2.42`)

## 동작 원리 및 숨겨진 전역 부작용

- ComfyUI `comfy/model_management.py:551-558`에서 `--fast fp16_accumulation`을 켜면 단순히 `torch.backends.cuda.matmul.allow_fp16_accumulation = True`만 설정하는 것이 아니라 **`PRIORITIZE_FP16 = True`를 전역으로 활성화**함.
- 이로 인해 `supported_inference_dtypes`에 `torch.float16`이 포함된 모델(`Anima`, `Krea 2`)이 **묵시적으로 BF16 → FP16으로 강제 전환**됨 (`MOSSImage`는 목록에 `float16`이 없어 면역):
  1. **Anima BF16 (`ISSUE-004`)**: `unet_dtype()`(`:1162-1164`)가 모델을 FP16으로 로드 → `predict2.py:913-918` 오버플로 우회 코드가 잔차 스트림을 FP32로 업캐스트 → 28개 블록 × 6회 = **forward당 168회 `FP32 ↔ FP16` 전체 텐서 캐스트** 발생 (`dtype_cast` `0.07 ms → 202.39 ms`, **2,831×** 증가).
  2. **Krea 2 Raw FP8 (`ISSUE-005`)**: `unet_manual_cast()`(`:1197-1199`)가 `compute_dtype`을 BF16 → FP16으로 전환 → `quant_ops.py:101-106` 동적 FP8 양자화 추가 clamp 경로 + FP16 10-bit 누적 오차가 Massive Activations(`~1,920`) 및 `--use-ck-attention` INT8 오차와 중첩되어 고주파 그레인·우측 재킷/어깨 환각 유발.

## L4 Probe P3-A 실측 검증 (`PRIORITIZE_FP16=False` 패치 효과)

| 모델 | 모드 | `PRIORITIZE_FP16` | `allow_fp16_acc` | `weight / compute` | `dtype_cast` / fwd | Denoise 시간 | PSNR (dB) |
|---|---|---:|---:|---|---|---:|---:|
| **Anima BF16** | `baseline` | `False` | `False` | `bf16 / bf16` | `0.07 ms` | `26.22 s` | Ref |
| **Anima BF16** | `stock_fp16acc` | **`True`** | `True` | `fp16 / fp16` | **`202.39 ms` (2,831×)** | **`33.85 s` (`0.77×`)** | **`21.57 dB`** |
| **Anima BF16** | **`patch_no_prioritize_fp16`** | **`False`** | **`True`** | `bf16 / bf16` | **`0.08 ms`** | **`26.73 s`** | **`59.14 dB`** |
| **Krea 2 FP8** | `baseline` | `False` | `False` | `fp8 / bf16` | `426.1 ms` | `166.98 s` | Ref |
| **Krea 2 FP8** | `stock_fp16acc` | **`True`** | `True` | `fp8 / fp16` | `426.2 ms` | `143.42 s` | **`26.90 dB`** |
| **Krea 2 FP8** | **`patch_no_prioritize_fp16`** | **`False`** | **`True`** | `fp8 / bf16` | `427.1 ms` | **`135.10 s`** | **`58.88 dB`** |

## 안전 / 금지 정책

- **금지**: 패치 없는 **순정 `--fast fp16_accumulation` (및 전체 `--fast`)**를 Anima BF16 또는 Krea 2 FP8에서 사용 금지 (Anima `37%` 속도 저하, Krea 2 PSNR `23.01 dB` + 우측 환각).
- **안전 대안**:
  - Anima BF16: `--fast` 전체 **OFF**.
  - Krea 2 FP8: safe `--fast` 부분집합만 사용 (`--fast fp8_matrix_mult cublas_ops autotune`).
  - 패치 환경: `PRIORITIZE_FP16 = False`를 유지한 채 `allow_fp16_accumulation = True`만 활성화 시 Anima `59.14 dB`, Krea 2 `58.88 dB` 보존.
