# Architecture — optimization_record

## 1. 데이터 흐름

```text
[입력 풀]                                    [실험 · 사고 격리]                              [모델 허브 (자동 생성)]
techniques/L1..L6.json                       experiments/<exp_id>/                          models/
benchmarks/<id>/benchmark.json  ──▶ start ──▶  ├── spec.json (현재 챔피언 + 예정 파일)       ├── catalog.json
                                               ├── raw/<run_id>/run.json + artifacts/        ├── index.md
                                               └── report.md  ◀──────── optrec build ──────▶ └── <model_key>/
                                             issues/<exp_id>/                                      ├── state.json
                                               ├── debug/ (예상 밖 사고 시 격리)                    ├── summary.md
                                               ├── issue.json                                      └── recipes/
                                               └── issue.md
```

## 2. 정형 JSON 위치 (단일 스키마 정의: `src/optimization_record/schema.py`)

| 경로 | 스키마 클래스 | 역할 |
| --- | --- | --- |
| `techniques/L1_hardware.json` ~ `L6_micro_train.json` | `TechniqueLayerFile` | 계층(`L1~L6`, [optimization-layers.md](optimization-layers.md) 기준 + `L6` 경량 학습)별 기법, 요구 SM, 충돌 ID, 구현체(`impls`) |
| `benchmarks/<bench_id>/benchmark.json` | `BenchmarkSpec` | 기본/선정 태스크, 실행 패턴(`single`/`repeat`/`micro_train`), 표준 단계(`stages`), 정량·정성 평가 기준 |
| `experiments/<exp_id>/spec.json` | `ExperimentSpec` | 실험 대상, 현재 챔피언 기준선(`champion_ref`), 예산, 예정 파일 목록(`expected_files`) |
| `experiments/<exp_id>/raw/<run_id>/run.json` | `RunRecord` | 계층별 적용 기법(`L1~L6`), 단계별 시간·VRAM, 정량 수치, 정성 판정, 결과(`outcome`) |
| `issues/<exp_id>/issue.json` | `IssueRecord` | 계획 외 실행 사고의 상태(`resolved`/`workaround`/`blocked`), 발생 단계, 원인·해결 |
| `models/<model_key>/state.json` | `optrec build` 자동 생성 | `(GPU × Benchmark)`별 현재 챔피언, 교체 히스토리, `envelope`/`conditional`/`avoid`, 연결 이슈 |
| `models/catalog.json` | `optrec build` 자동 생성 | 전체 모델×GPU 챔피언 통합 조회 인덱스 |

## 3. 패키지 구성 (`src/optimization_record/`)

| 모듈 | 역할 |
| --- | --- |
| `schema.py` | JSON 스키마 데이터클래스 및 엄격 검증(고정 Enum, 100자 1줄 제한, 상대 경로) |
| `probes.py` | 외부 자원 계측기(`HardwareProbe`) 및 단계별 체크포인트 계측기(`StageRecorder`) |
| `drift.py` | `spec.json`의 `expected_files` 대비 예정 외 파일 이탈 감지(`check_experiment_drift`) |
| `scaffold.py` | `optrec start` 구현 (`experiments/<exp_id>/` + `issues/<exp_id>/` 동시 생성, 현재 챔피언 로드) |
| `report_md.py` | `experiments/<exp_id>/report.md`, `issues/<exp_id>/issue.md` 결정론적 Markdown 생성 |
| `hub.py` | `optrec build` 및 `optrec query` 구현 (빈 `issues/` 정리, `models/` 상태·카탈로그·요약표 생성) |
| `audit.py` | Hugging Face 저장소 및 로컬 디렉터리 정적 보안 스캐너 |
| `path_check.py` | Git 추적·스테이징 파일 내 하드코딩 로컬 경로 검사 |
| `quality/` | 텍스트 품질 채점 보조 (`caption.py`, `math_grade.py`) |
| `cli.py` | `optrec` CLI (`start`, `check`, `build`, `query`, `audit`) |
