# optimization_record

`(모델 × GPU × 태스크)`별 추론 및 학습(`D4`) 최적화 실측 기록을 관리하고, 다른 프로젝트에서 바로 가져다 쓸 검증된 실행 레시피와 기준선을 제공하는 허브입니다.

## 바로가기

- **모델 최적화 허브**: [models/index.md](models/index.md) · [models/catalog.json](models/catalog.json)
- **실행 환경 목록**: [runtimes/index.md](runtimes/index.md)
- **기법 카탈로그**: [techniques/index.md](techniques/index.md) · [techniques/catalog.json](techniques/catalog.json)
- **벤치마크 템플릿 목록**: [bench_templates/index.md](bench_templates/index.md)
- **설계 문서**: [direction.md](docs/direction.md) · [architecture.md](docs/architecture.md) · [optimization-layers.md](docs/optimization-layers.md) · [metrics-and-anatomy.md](docs/metrics-and-anatomy.md) · [AGENTS.md](AGENTS.md)

## 폴더 구조

| 경로 | 역할 |
| --- | --- |
| `models/` | 다른 프로젝트용 실측 허브 (`index.md`, `catalog.json`, `<model_key>/state.json`·`summary.md`·`recipes/`) |
| `bench_templates/` | **`D1~D6` 벤치마크 템플릿** — `common/`(공통 골격·스크립트) + `<modality>/`(모달리티별 차이·정성 과업 선별표) |
| `techniques/` | 최적화 기법 통합 풀 (`catalog.json`, 자동 생성 `index.md`, 기법별 다중 `D1~D6` 깊이·구현체) |
| `runtimes/` | 모델 횡단 실행 환경 가이드 (`index.md`, `<runtime>/overview.md` — `D1~D6` 구조·함정·커스텀) |
| `experiments/<exp_id>/` | 정상 실험 전용 폴더 (`spec.json`, `raw/<run_id>/run.json`, 자동 생성 `report.md`) |
| `issues/<exp_id>/` | 계획 외 실행 사고·디버깅 격리 폴더 (`debug/`, `issue.json`, 자동 생성 `issue.md`) |
| `src/optimization_record/` | 스키마 검증, `HardwareProbe`/`StageRecorder`, 이탈 감지, Markdown·허브 빌더, `optrec` CLI |
| `tests/` | 로컬 CPU 오프라인 단위 테스트 (`uv run pytest`) |

## 현재 관리 현황

| 축 | 관리 중인 항목 | 연결 문서 |
| --- | --- | --- |
| **모델 패밀리** | **image**: `krea` ([krea2](models/krea2/summary.md)) · `moss` ([moss_image](models/moss_image/summary.md))<br>**lm**: `muse` ([muse_glimmer_15_30b](models/muse_glimmer_15_30b/summary.md)) · `qwen` ([qwen4_35b_a3b](models/qwen4_35b_a3b/summary.md)) | [models/index.md](models/index.md) |
| **GPU** | `NVIDIA L4 24GB` (Colab L4, SM89) · `NVIDIA RTX PRO 6000 Blackwell 96GB` (Colab G4, SM120) | [models/index.md](models/index.md) |
| **실행 환경 (`runtimes/`)** | [ComfyUI](runtimes/comfyui/overview.md) · [vLLM](runtimes/vllm/overview.md) | [runtimes/index.md](runtimes/index.md) |
| **기법 풀 (`techniques/`)** | `D1~D6` 15개 기법 (`comfy_kitchen_cuda_int8`, `ck_int8_attention`, `kv_nvfp4`, `easycache`, `spectrum` 등) | [techniques/index.md](techniques/index.md) |
| **벤치마크 템플릿** | `common` (`d2_kernel_micro`, `d4_diffusion_step`, `d4_ar_step`, `micro_train_lora`) · `image` (`t2i_default`) · `lm` (`lm_default`, `llm_caption_json`, `math`) · `audio` (`tts_default`) | [bench_templates/index.md](bench_templates/index.md) |

## 추후 확장 (구현 예정)

- **학습 (`D4 Training`) 실측 체계**: `micro_train_lora` 골격을 실제 학습 실험·허브 파이프라인으로 확장
- **추가 모달리티 템플릿**: `video`, `3d`, `vla` 기본 파이프라인 및 공통 실행 러너 연동
- **추가 실행 환경 (`runtimes/`)**: `SGLang`, `Strata`, `Unsloth` 등 모델 횡단 런타임 가이드 추가

## 빠른 실행 (로컬 CPU)

```cmd
uv sync --group dev
uv run pytest
uv run optrec check
uv run optrec build
uv run optrec query --target hub
uv run optrec query --target hub --family qwen --quant fp8
uv run optrec query --target techniques --depth D2
uv run optrec query --target benchmarks --modality lm
```

### 새 실험 시작

```cmd
uv run optrec start 20270101_krea2_l4_test --model krea2 --family krea --gpu "NVIDIA L4 24GB" --bench t2i_default --kind challenger
```
