# EasyCache (`caching_or_skip`)

- **카테고리**: `caching_or_skip`
- **지원 모델 (검증됨)**: Anima, MOSS-Image, Krea 2 Raw / Turbo
- **검증 환경**: Colab NVIDIA L4 (24 GB, `sm_89`, `PyTorch 2.14.1+cu130`, `comfy-kitchen 0.2.42`, `--disable-dynamic-vram --highvram`)

## 동작 원리

- 이전 스텝의 모델 출력 변화량(residual delta)을 누적 추정해 변화율이 임계값(`threshold`) 이하인 중간 스텝을 **0차 잔차 재사용(zero-order residual hold)**으로 건너뜀.
- ComfyUI 내장 `comfy_extras/nodes_easycache.py` (`EasyCache` / `LazyCache`)에 구현됨.
- L4 Probe P3-D에서 `subsample_factor=8` vs `1`이 동일한 `14/30 fwds`, `23.35 dB` vs `23.35 dB` (`13.36s` vs `13.15s`)를 기록해, 후반부 평활화 원인은 공간 서브샘플링(`::8`)이 아니라 0차 잔차 유지(`cache_diff`)임을 확인함.

## L4 실측 성능 및 품질 트레이드오프

| 모델 | 설정 | 소요 시간 (기준 대비) | 속도 배율 | 품질 지표 (PSNR / HF Ratio) |
|---|---|---:|---:|---|
| **Anima BF16** (30s `euler/simple`) | `t=0.20, s=0.20, e=0.80` | `14.0–15.3 s` (vs `25.4 s`) | `1.66–1.81×` | PSNR `21.2–29.4 dB`, HF `0.83–0.94` |
| **Anima BF16** (20s `dpmpp_2m/simple`) | `t=0.20, s=0.20, e=0.85` | `11.0 s` (vs `25.4 s`) | `2.31×` | 눈·손 선명, 붕괴 0건 |
| **MOSS-Image INT8** (28s `euler/sgm_uniform`) | `t=0.25, s=0.20, e=0.85` | `18.1–19.7 s` (vs `38.5 s`) | `1.95–2.12×` | Photo PSNR `28.5–30.7 dB`, HF `0.94–1.01` |
| **MOSS-Image INT8** (25s `er_sde/simple`, CFG 2.5) | `t=0.20, s=0.20, e=0.85` | `23.2 s` (vs `38.5 s`) | `1.66×` | 가장 선명한 직물/머리카락 질감 (`HF 1.13`) |
| **MOSS-Image INT8** + `SchedCFG 65%` | `SchedCFG 65% + EC(0.20–0.25)` | `18.27 s` (vs `47.24 s`) | `2.59×` | PSNR `36.14 dB`, VRAM `5.87 GB` |
| **Krea 2 Raw FP8** (32s `euler/simple`) | `--use-ck-attention` + safe `--fast` + `EC(0.20, s=0.25, e=0.80)` | `61.6–79.0 s` (vs `137–177 s`) | `1.74–2.87×` | PSNR `24.7–27.2 dB`, HF `0.92–0.97` |

## 권장 파라미터 및 안전 / 금지 조합

- **권장 범위**: `threshold=0.20–0.25`, `start_percent=0.20–0.25`, `end_percent=0.80–0.85` (초반 구도·후반 디테일 스텝 보호).
- **안전 조합**: `SDPA` / `--use-ck-attention` + `Scheduled CFG 60–65%` + safe `--fast` (`cublas_ops`, `fp8_matrix_mult`, `autotune`).
- **금지 조합 (코드 검증됨)**:
  1. **`split` CFG 래퍼를 `EasyCache`보다 바깥(먼저) 등록 금지** (`ISSUE-006`): `uncond` 호출에서 `skip_current_step=False`가 초기화되어 캐시된 `cond`와 신규 `uncond`가 비대칭 결합되며 고주파 반점 노이즈 붕괴 발생. 반드시 `EasyCache`를 **최외곽(먼저)** 등록.
  2. **순정 `TorchCompileModel` + `EasyCache` 병용 금지** (`ISSUE-004`): `nodes_easycache.py:60` (`float ↔ Tensor`) 및 `:85` (`approx_output_change_rates.append(...)` 리스트 성장)로 인해 Dynamo `recompile_limit(8)` 초과. `easycache_forward_wrapper`에 `@torch.compiler.disable` 데코레이터 적용 시 25스텝 동안 리컴파일 `0`회 확인.
