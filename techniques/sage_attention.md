# SageAttention 2 (`attention_kernel`)

- **카테고리**: `attention_kernel`
- **구현 / 플래그**: ComfyUI `--use-sage-attention` (`comfy/ldm/modules/attention.py:716, 740`) 또는 모듈별 패치(`PatchSageAttentionKJ`)
- **검증 환경**: Colab NVIDIA L4 (24 GB, `sm_89`, `PyTorch 2.14.1+cu130`)

## 동작 원리 및 ComfyUI 코드상 함정

- Q/K를 저정밀도(INT8 등)로 양자화해 타일드 어텐션 커널로 가속함.
- **ComfyUI 순정 `--use-sage-attention`의 3중 결함** (`ISSUE-007`):
  1. `comfy/ldm/modules/attention.py:740`에 **`smooth_k=False`가 하드코딩**되어 채널별 K 평균 제거(이상치 방어)가 꺼짐.
  2. `comfy/ldm/krea2/model.py:99-100, 157-166`의 **`TextFusionTransformer`**(`seq_len=12`, 비정규화 Qwen3-VL-4B 12개 hidden layer 혼합)에 `low_precision_attention=False` 우회가 없어 전역 `--use-sage-attention` 적용 시 타일 크기보다 작은 시퀀스 + 극단적 이상치가 그대로 양자화됨.
  3. `krea2/model.py:80-84`에서 `q`/`k`만 FP32 `QKNorm`을 거치고 **`v = self.wv(x)`는 정규화되지 않아** Massive Activations(`~1,920`)가 INT8/FP16-accum 커널에서 `Inf`/`NaN`으로 발산 → **검은 화면 붕괴**.

## L4 Probe P3-C 실측 결과 (Krea 2 Raw FP8)

| 모드 | Denoise 시간 | SDPA 대비 PSNR | 코드 레벨 토글 |
|---|---:|---:|---|
| `baseline_sdpa` | `141.75 s` | Ref | PyTorch SDPA |
| `sage_stock_global` | `146.25 s` | **`20.20 dB`** | 순정 ComfyUI (`TextFusion` 미우회 + `smooth_k=False`) |
| `sage_bypass_text_fusion` | `142.51 s` | `22.70 dB` (`+2.50 dB`) | `TextFusionTransformer`에 `low_precision_attention=False` |
| **`sage_bypass_and_smooth_k`** | `143.49 s` | **`34.02 dB` (`+13.82 dB`)** | `TextFusion` 우회 + **`smooth_k=True`** |

## GPU 호환성 및 안전 / 금지 조합

- **GPU 호환**:
  - `SageAttention 2 / 2++`: L4 (`sm_89`), Ampere (`sm_86`), Hopper (`sm_90`) 지원 (Krea 2는 반드시 패치 필요).
  - `SageAttention 3` (FP4): **Blackwell (`sm_120`) 전용** (L4/Ampere/Hopper 불가).
- **금지 조합**: Krea 2에서 **패치 없는 전역 `--use-sage-attention` 금지**.
- **권장 대안 (L4 Krea 2)**: `--use-ck-attention` (`comfy_kitchen` INT8 어텐션) + safe `--fast` (`cublas_ops`, `fp8_matrix_mult`, `autotune`). *(반대로 Anima BF16에서는 56회 `prequantize_int8_attention` 오버헤드 및 PSNR `15.05 dB` 저하 때문에 `--use-ck-attention` 대신 SDPA 권장.)*
