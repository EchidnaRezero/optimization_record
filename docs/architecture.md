# Architecture — optimization_record

> 진단 깊이(`D1~D6`), 아키텍처 내부(`L1~L7`), `weights` 경계 정의는 [optimization-layers.md](optimization-layers.md)를, 4대 관리 체계(`bench_templates/` · `techniques/` · `runtimes/` · `models/`)는 [direction.md](direction.md)를 참조한다.

## 1. 데이터 흐름

```text
[입력 · 기준 풀]                              [실험 · 사고 격리]                              [모델 허브 (자동 생성)]
techniques/catalog.json (D1..D6 복수)        experiments/<exp_id>/                          models/
bench_templates/<modality>/<id>/ (D1..D6) ─▶   ├── spec.json (family + 챔피언 + 예정 파일)   ├── catalog.json
runtimes/<runtime>/overview.md (실행 환경)     ├── raw/<run_id>/run.json (weights + 기법)    ├── index.md
                                               └── report.md  ◀──────── optrec build ──────▶ └── <model_key>/
                                             issues/<exp_id>/                                      ├── state.json
                                               ├── debug/ (예상 밖 사고 시 격리)                    ├── summary.md (by_quant + runtime 링크)
                                               ├── issue.json                                      └── recipes/
                                               └── issue.md
```

## 2. 정형 JSON 및 관리 영역 (단일 스키마 정의: `src/optimization_record/schema.py`)

| 경로 | 스키마 / 형식 | 역할 |
| --- | --- | --- |
| `techniques/catalog.json` | `TechniqueCatalog` | 통합 최적화 기법 풀 — 각 기법의 작용 깊이(`depths: ["D1".."D6"]`), 선택 `arch_levels` (`L1..L7`), 요구 SM, 충돌 ID, 구현체(`impls`) |
| `bench_templates/<modality>/<id>/benchmark.json` | `BenchmarkSpec` (+ 선택 스크립트·선별표) | `common/`(`D1~D4` 공통 골격) + `<modality>/`(모달리티별 특화, `extends` 지원). 측정 깊이(`D1~D6`), `stages`, 지표·정성 기준, `dataset_ref`/`script_ref` |
| `runtimes/<runtime>/overview.md` | Markdown (+ 부속 참고표) | ComfyUI·vLLM 등 모델 횡단 실행 환경 가이드 (`D1~D6` 구조·병목·커스텀 포인트·필수 빌드·함정) |
| `experiments/<exp_id>/spec.json` | `ExperimentSpec` | 실험 대상(`model_key`, `model_id`, `family`), 현재 챔피언 기준선(`champion_ref`), 예산, 계획 변경(`depth`), 예정 파일 목록(`expected_files`) |
| `experiments/<exp_id>/raw/<run_id>/run.json` | `RunRecord` | 정적 파일 축(`weights`: `checkpoint`, `quant`, `format`), `runtime`, 적용 기법(`techniques`), `D1~D6` 투영 뷰, 단계별 시간·VRAM(`stages`), 정량·정성 결과, `outcome` |
| `issues/<exp_id>/issue.json` | `IssueRecord` | 계획 외 실행 사고의 상태(`resolved`/`workaround`/`blocked`), 발생 단계, 원인·해결 |
| `models/<model_key>/state.json` | `optrec build` 자동 생성 | `(GPU × Benchmark)`별 현재 챔피언, `by_quant`(양자화별 최고 기록), 교체 히스토리, `envelope`/`conditional`/`avoid`, 연결 이슈 |
| `models/catalog.json` | `optrec build` 자동 생성 | 전체 모델×GPU 챔피언 통합 조회 인덱스 (`family`, `weights`, `quants_measured`, `applied_depths` 포함) |

## 3. 패키지 구성 (`src/optimization_record/`)

| 모듈 | 역할 |
| --- | --- |
| `schema.py` | JSON 스키마 데이터클래스 및 엄격 검증(`DEPTHS` `D1~D6`, `ARCH_LEVELS` `L1~L7`, `WeightsInfo`, `BenchmarkSpec`, 100자 1줄 제한, 상대 경로) |
| `probes.py` | 외부 자원 계측기(`HardwareProbe`) 및 단계별 체크포인트 계측기(`StageRecorder`) |
| `drift.py` | `spec.json`의 `expected_files` 대비 예정 외 파일 이탈 감지(`check_experiment_drift`) |
| `scaffold.py` | `optrec start` 구현 (`experiments/<exp_id>/` + `issues/<exp_id>/` 동시 생성, 현재 챔피언·`family` 로드) |
| `report_md.py` | `experiments/<exp_id>/report.md`, `issues/<exp_id>/issue.md` 결정론적 Markdown 생성 (`D1~D6` 투영 포함) |
| `hub.py` | `optrec build` 및 `optrec query` 구현 (빈 `issues/` 정리, `models/` 상태·`by_quant`·`runtimes/` 링크·카탈로그·요약표 생성) |
| `audit.py` | Hugging Face 저장소 및 로컬 디렉터리 정적 보안 스캐너 |
| `path_check.py` | Git 추적·미추적·스테이징 파일 내 하드코딩 로컬 경로 검사(출력 마스킹) |
| `quality/` | 텍스트 품질 채점 보조 (`caption.py`, `math_grade.py`) |
| `cli.py` | `optrec` CLI (`start`, `check`, `build`, `query`, `audit`) |
