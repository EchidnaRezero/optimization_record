# Scheduled CFG (`caching_or_skip`)

- **카테고리**: `caching_or_skip`
- **구현 / 노드**: `KJNodes` (`Scheduled CFG`)
- **검증 환경**: Colab NVIDIA L4 (24 GB, `sm_89`, `PyTorch 2.14.1+cu130`)

## 동작 원리

- 디노이징 후반부(`60–65%` 이후)에 **Classifier-Free Guidance(CFG)를 `1.0`으로 전환**해 `uncond` 브랜치 forward 호출을 생략함.
- 초반 구도·프롬프트 정렬 단계는 원래 CFG로 유지하고, 미세 질감 수렴 단계에서만 `uncond` 연산을 제거하므로 **추가 VRAM 없이 무손실에 가까운 가속**을 제공함.

## L4 실측 성능 및 품질 트레이드오프

| 모델 | 설정 | 소요 시간 (기준 대비) | 속도 배율 | VRAM | PSNR (dB) |
|---|---|---:|---:|---:|---:|
| **Anima BF16** (`civitai_02`, 30s CFG 4) | `baseline` | `25.75 s` | `1.00×` | `5.37 GB` | Ref |
| **Anima BF16** | `cfg_scheduled_65` / `cfg_scheduled_60` | `20.00 / 19.33 s` | `1.29 / 1.33×`* | `5.37 GB` | `25.56 / 24.86 dB` |
| **Anima BF16** | **`cfg_sched60_ec20`** (`SchedCFG 60% + EasyCache 0.20`) | **`12.96 s`** | **`1.99×`**\* | `5.37 GB` | `19.50 dB` |
| **MOSS-Image INT8** (`civitai_01`, 28s) | `baseline` | `47.24 s` | `1.00×` | `5.87 GB` | Ref |
| **MOSS-Image INT8** | **`schedcfg65`** (`65% → CFG 1`) | **`38.62 s`** | **`1.22×`** | `5.87 GB` | **`48.20 dB` (사실상 무손실)** |
| **MOSS-Image INT8** | **`schedcfg65_ec20`** (`SchedCFG 65% + EasyCache 0.20`) | **`18.27 s`** | **`2.59×`** | `5.87 GB` | **`36.14 dB`** |

*\* 참고: Anima 속도 배율은 위 표의 `baseline 25.75 s` 기준 직접 계산값(`25.75/20.00 = 1.29×`, `25.75/19.33 = 1.33×`, `25.75/12.96 = 1.99×`). 원본 `REPORT.md` 표에는 `1.25 / 1.30×` 및 `1.93×`로 기재되어 있음(`~25.0 s` 기준선 환산치로 추정).*

## 프로파일러 관찰 (`torch.profiler`)

- 스텝당 `bf16_gemm` / `int8_gemm` 커널 구성은 변화 없음(Anima `bf16_gemm` `841.3 → 909/927 ms`, MOSS `int8_gemm` `246.0 → 252.5 ms`). 가속은 순수하게 **후반부 `uncond` 패스 수 감소**에서 발생함.

## 안전 / 금지 조합

- **안전 조합**: `EasyCache(t=0.20–0.25, s=0.20–0.25, e=0.80–0.85)`, `INT8 ConvRot` 양자화 가중치와 안전하게 중첩 가능.
- **참고**: 이미 `CFG=1.0`으로 동작하는 증류 모델(Turbo, DMD, eDMD)에는 추가 효과가 없음.
