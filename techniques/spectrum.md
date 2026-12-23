# Spectrum (`caching_or_skip`)

- **카테고리**: `caching_or_skip`
- **구현 / 노드**: Chebyshev 다항식 외삽 예측 기반 스텝 스킵 (`ComfyUI-Spectrum-KSampler`, `ComfyUI-Spectrum-MOSS`)
- **검증 환경**: Colab NVIDIA L4 (24 GB, `sm_89`, `PyTorch 2.14.1+cu130`)

## 동작 원리

- 워밍업 스텝 동안 수집한 출력 이력에 **Chebyshev 다항식 회귀(ridge 정규화)**를 적합해, 이후 스텝의 모델 출력을 직접 추론 대신 예측값과 블렌딩(`window`, `blend_w`)하여 건너뜀.
- **0차 유지(`EasyCache`) 대비 장점**: 차수가 낮은 안전 설정(`degree=3, ridge=0.50`)에서는 궤적 곡률을 반영해 동일 스텝 스킵 대비 더 높은 PSNR/HF 보존율을 보일 수 있음.
- **주의점**: 고차수·약한 정규화(`degree=6, ridge=0.05`)는 **Runge 발산(백화 붕괴, `3.61 dB`)**을 유발함.

## L4 실측 성능 및 품질 트레이드오프

| 모델 | 설정 | 소요 시간 (기준 대비) | 스킵 수 | 속도 배율 | PSNR / HF Ratio |
|---|---|---:|---:|---:|---|
| **Anima BF16** (기준 `24.38 s`) | `EasyCache 0.20` (비교군) | `14.30 s` | — | `1.70×` | `21.46 dB`, `HF 0.922` |
| **Anima BF16** (기준 `24.38 s`) | **`Spectrum d3_safe`** (`degree=3, ridge=0.50, warmup=8, stop=0.80, window=1, blend_w=0.5`) | `16.88 s` | `8 skips` | `1.44×` | **`23.37 dB`, `HF 0.955`** (`EasyCache` 대비 고충실도) |
| **Anima BF16** (기준 `24.38 s`) | `Spectrum d6_aggr` (`degree=6, ridge=0.05`) | `11.45 s` | — | `2.13×` | **`3.61 dB` (Runge 백화 붕괴 — 금지)** |
| **MOSS-Image INT8** (테스트 래퍼) | 테스트된 Spectrum 래퍼 설정 | `30.29 s` | `0 skips` | `1.00×` | `99.0 dB` (기준과 동일, 스킵 미발동) |
| **MOSS-Image INT8** (비교군) | `EasyCache 0.20` | `19.38 s` | — | `1.66×` | `36.48 dB` |

## 안전 / 금지 설정

- **안전 설정 (Anima 검증)**: `degree=3`, `ridge=0.50`, `warmup=8`, `stop=0.80`, `window=1`, `blend_w=0.5`.
- **고스텝 모델 주의**: Krea 2 Raw 52-step 등 긴 궤적에서는 최소 `>=20%` warmup 권장.
- **금지 설정**: `degree=6, ridge=0.05` 같은 공격적 고차수·저정규화 설정 (Runge 발산으로 화이트아웃 붕괴).
