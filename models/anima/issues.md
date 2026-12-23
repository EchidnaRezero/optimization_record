# Anima — Issues

## ISSUE-004: BF16 `--fast fp16_accumulation` 37% 속도 저하 및 `TorchCompileModel + EasyCache` Dynamo 리컴파일 한계
- **날짜**: 2026-11-26
- **상태**: `resolved`
- **환경**: Colab L4 (24 GB, `sm_89`), `anima-base-v1.0` BF16, ComfyUI `--fast fp16_accumulation`, `TorchCompileModel(inductor)`, `comfy_extras/nodes_easycache.py`
- **증상**:
  1. `--fast fp16_accumulation` 활성화 시 소요 시간이 `25.39s → 34.64s` (`0.73×`, 약 37% 느려짐), PSNR이 `21.57 dB`로 저하됨.
  2. `TorchCompileModel(inductor) + EasyCache` 조합 시 `torch._dynamo` `config.recompile_limit (8)`에 도달해 Rep 2 정상 상태(`16.00s`)가 미컴파일 `EasyCache`(`15.31s`)보다 느려짐.
- **원인**:
  1. `comfy/model_management.py:551-558`이 `PRIORITIZE_FP16=True`를 전역 설정 → `unet_dtype()`(`:1162-1164`)가 Anima를 FP16으로 로드 → `predict2.py:913-918` 오버플로 우회 코드가 잔차 스트림을 FP32로 업캐스트 → 28개 블록 × 6회 = **forward당 168회 `FP32 ↔ FP16` 전체 텐서 캐스트** (`dtype_cast` `0.07 → 202.39 ms`, 2,831× 증가).
  2. `nodes_easycache.py:60`의 `cumulative_change_rate`가 `float ↔ Tensor`로 진동하고 `:85`의 `approx_output_change_rates.append(...)` Python 리스트가 성장해 Dynamo 가드 실패를 반복 유발.
- **해결**:
  1. Anima BF16에서 `--fast` 전체 OFF (또는 `PRIORITIZE_FP16=False` 패치 적용 시 `59.14 dB`, `0.08 ms` `dtype_cast` 복구).
  2. `easycache_forward_wrapper`에 `@torch.compiler.disable` 데코레이터 적용 시 25스텝 동안 리컴파일 `0`회 확인. 미패치 환경에서는 미컴파일 SDPA + `EasyCache(0.20, 0.20, 0.80)` 권장.
- **근거**: [techniques/fp16_accumulation.md](../../techniques/fp16_accumulation.md), [techniques/easycache.md](../../techniques/easycache.md)
