# optimization_record

`(모델 × GPU × 태스크)`별 추론 및 학습(`D4`) 최적화 실측 기록을 관리하고, 다른 프로젝트에서 바로 가져다 쓸 검증된 실행 레시피와 기준선을 제공하는 허브입니다.

## 바로가기

- **모델 최적화 허브 (자동 생성 전체 요약표)**: [models/index.md](models/index.md) · [models/catalog.json](models/catalog.json)
- **실행 환경 가이드 (플랫폼 함정·커스텀 포인트)**: [ComfyUI](runtimes/comfyui/overview.md) · [vLLM](runtimes/vllm/overview.md)
- **설계 문서**: [direction.md](docs/direction.md) · [architecture.md](docs/architecture.md) · [optimization-layers.md](docs/optimization-layers.md) · [AGENTS.md](AGENTS.md)

## 폴더 구조

| 경로 | 역할 |
| --- | --- |
| `models/` | 다른 프로젝트용 실측 허브 (`catalog.json`, `index.md`, `<model_key>/state.json`·`summary.md`·`recipes/`) |
| `bench_templates/` | **`D1~D6` 벤치마크 템플릿** — `common/`(공통 골격·스크립트) + `<modality>/`(모달리티별 차이·정성 과업 선별표) |
| `techniques/catalog.json` | 최적화 기법 통합 풀 — 각 기법의 작용 깊이(`D1~D6`, 복수 표기)와 구현체(`impls`) 정의 |
| `runtimes/` | 모델 횡단 실행 환경 가이드 (`comfyui/`, `vllm/`, 추후 `sglang/`, `strata/`, `unsloth/` — `D1~D6` 구조·함정·커스텀) |
| `experiments/<exp_id>/` | 정상 실험 전용 폴더 (`spec.json`, `raw/<run_id>/run.json`, 자동 생성 `report.md`) |
| `issues/<exp_id>/` | 계획 외 실행 사고·디버깅 격리 폴더 (`debug/`, `issue.json`, 자동 생성 `issue.md`) |
| `src/optimization_record/` | 스키마 검증, `HardwareProbe`/`StageRecorder`, 이탈 감지, Markdown·허브 빌더, `optrec` CLI |
| `tests/` | 로컬 CPU 오프라인 단위 테스트 (`uv run pytest`) |

## 빠른 실행 (로컬 CPU)

```cmd
uv sync --group dev
uv run pytest
uv run optrec check
uv run optrec build
uv run optrec query --target hub
uv run optrec query --target hub --family qwen --quant fp8
uv run optrec query --target techniques --depth D2
uv run optrec query --target benchmarks --modality text
```

### 새 실험 시작

```cmd
uv run optrec start 20270101_krea2_l4_test --model krea2 --family krea --gpu "NVIDIA L4 24GB" --bench t2i_default --kind challenger
```
