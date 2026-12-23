# Krea 2 — Issues

## ISSUE-005: Raw FP8 `--fast fp16_accumulation` 고주파 그레인 및 우측 환각 아티팩트
- **날짜**: 2026-11-26
- **상태**: `resolved`
- **환경**: Colab L4 (24 GB, `sm_89`), `krea2_raw_fp8_scaled.safetensors`, ComfyUI `--fast fp16_accumulation`, `--use-ck-attention`
- **증상**: `--use-ck-attention` + 전체 `--fast` 조합 시 스텝당 시간 증가(`2.035 → 2.138 s/fwd`), PSNR `23.01 dB` 급락, `HF Ratio 1.068`, 우측 가장자리 재킷/어깨 환각 아티팩트 발생.
- **원인**: `comfy/model_management.py:551-558`에서 `--fast fp16_accumulation`이 `PRIORITIZE_FP16=True`를 켜면서 `unet_manual_cast()`(`:1197-1199`)가 `Krea2`의 `compute_dtype`을 BF16 → FP16으로 강제 전환. `quant_ops.py:101-106` 동적 FP8 양자화 추가 clamp 경로와 FP16 10-bit 누적이 Massive Activations(`~1,920`) 및 `--use-ck-attention` INT8 오차와 중첩됨.
- **해결**: `--fast`에서 `fp16_accumulation`을 제외(`cublas_ops`, `fp8_matrix_mult`, `autotune`만 유지)하거나 `PRIORITIZE_FP16=False` 패치 적용(`58.88 dB` 복구). 필요 시 `EasyCache(threshold=0.20, start=0.25)` 조합(`61.60s`, `2.87×`, PSNR `27.16 dB`).
- **근거**: [techniques/fp16_accumulation.md](../../techniques/fp16_accumulation.md)

## ISSUE-006: `EasyCache` + `split` CFG 래퍼 등록 순서 오류로 인한 비대칭 노이즈 붕괴
- **날짜**: 2026-11-26
- **상태**: `resolved`
- **환경**: ComfyUI `WrappersMP.CALC_COND_BATCH`, `comfy_extras/nodes_easycache.py` (`EasyCache`와 `split` CFG 배치 래퍼 병용 환경 공통)
- **증상**: `split` CFG 배칭과 `EasyCache` 병용 시 전체 이미지에 고주파 반점 노이즈 붕괴가 발생하고 가속 배율이 절반 수준으로 하락(`uncond` 스텝 미스킵).
- **원인**: `split` CFG 래퍼가 `EasyCache`보다 바깥(먼저) 등록되면 `cond` 실행 후 `uncond` 실행 시 `skip_current_step=False`가 초기화되어, 캐시된 `cond`와 신규 `uncond`가 결합되는 비대칭 CFG가 발생함.
- **해결**: `EasyCache` 래퍼를 **최외곽(먼저)** 등록해 스텝당 `skip_current_step` 상태를 1회만 초기화하고 `cond`/`uncond`가 동기적으로 스킵되도록 수정.
- **근거**: [techniques/easycache.md](../../techniques/easycache.md)

## ISSUE-007: 전역 `--use-sage-attention` NaN / 검은 화면 붕괴
- **날짜**: 2026-11-26
- **상태**: `resolved` (패치 조건 검증됨)
- **환경**: Colab L4 (24 GB, `sm_89`), `krea2_raw_fp8_scaled` / `krea2_turbo`, ComfyUI `comfy/ldm/modules/attention.py`, `comfy/ldm/krea2/model.py`
- **증상**: 전역 `--use-sage-attention` 활성화 시 `NaN` 활성화와 함께 전체 검은 화면 붕괴(`sage_stock_global` PSNR `20.20 dB`, `146.25 s`).
- **원인**: (1) `attention.py:740`에 `smooth_k=False` 하드코딩, (2) `krea2/model.py:99-100, 157-166`의 `TextFusionTransformer`(`seq_len=12`, 비정규화 Qwen3-VL-4B 12개 hidden layer 혼합)가 `low_precision_attention=False` 우회 없이 저정밀 어텐션으로 디스패치, (3) `v = self.wv(x)`가 미정규화 상태로 Massive Activations(`~1,920`)에 노출됨.
- **해결**: 전역 `--use-sage-attention` 금지. SageAttention 사용 시 `TextFusionTransformer`에 `low_precision_attention=False` 우회 + `smooth_k=True` 적용(`+13.82 dB` 회복 → `34.02 dB`). L4 기본 권장안은 `--use-ck-attention` + safe `--fast`.
- **근거**: [techniques/sage_attention.md](../../techniques/sage_attention.md)

## L4 24GB FP8 + LoRA 재양자화 VRAM 초과
- **상태**: `known_limit`
- **증상**: `Krea 2 Turbo FP8 + 4-step LoRA` 조합 시 `comfy_kitchen` `requantize_from_float` (`ops.py:1683`) VRAM 스파이크로 L4 `22.03 GiB` 가용 한도 OOM.
- **해결**: 오프라인 FP32 병합 사용 또는 `Krea2-Anime v3.0 INT4 W4A4` (`7.42 GB` 가중치, `8.38 GB` VRAM) 고려.
