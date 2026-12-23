# Architecture — optimization_record

## 1. 계층 구조

```text
[1. Spec & Plan (Offline CPU)]                    [2. Execution & Probe (GPU)]          [3. Record, Store & Report (Offline CPU)]
ModelSpec + OptimizationCombo (예정)         ──▶  HardwareProbe (NVML/psutil/time) ──▶  raw/<run>/run_record.json (SSOT)
Backend Plan Builder                              + runners/ (http_server, comfyui)      ├── SQLite Index (store.py)
  (vllm, cli_runner, comfyui; pytorch 예정)         + BackendAdapter (예정)              └── design_template JSON -> report.html
```

## 2. 패키지 구성 (`src/optimization_record/`)

| 모듈 | 역할 | 상태 / GPU 필요 여부 |
| --- | --- | --- |
| `schema.py` | `RunRecord`, `EngineInfo`, `TechniqueEntry`, `ArtifactRef`, `StageTiming`, 병목 진단(`diagnose_bottlenecks`) (`HardwareSpec`, `Provenance`, `OptimizationCombo`는 **예정 (Planned)**) | 구현됨 / 불필요 |
| `specs.py` | 아키텍처 무관 `ModelSpec` 레지스트리 (JSON 로드 및 내장 스펙; YAML 로드는 **예정 (Planned)**) | 구현됨 / 불필요 |
| `probes.py` | 외부 공통 `HardwareProbe` (시간·RAM·NVML VRAM 선택 폴링, 미설치 환경 안전 폴백) | 구현됨 / 선택 |
| `backends/vllm.py` | vLLM `http_server` 오프라인 Plan 빌더 | 구현됨 / Plan 빌드 불필요 |
| `backends/cli_runner.py` | `llama.cpp`/`strata`/`torchrun` 등 CLI Plan 빌더 | 구현됨 / Plan 빌드 불필요 |
| `backends/comfyui.py` | ComfyUI 워크플로우 스냅샷 Plan 빌더 (`BackendAdapter` 통합 인터페이스 및 PyTorch/`inprocess_python` 어댑터는 **예정 (Planned)**) | 구현됨 / Plan 빌드 불필요 |
| `runners/` | `http_server.py`, `comfyui.py` 실행기 (PyTorch/`inprocess_python` 러너는 **예정 (Planned)**) | 구현됨 / GPU 런타임 필요 |
| `quality/` | 품질 채점·검증 보조 모듈 (`caption.py`, `math_grade.py`) | 구현됨 / 불필요 |
| `audit.py` | Hugging Face 저장소(0바이트 메타데이터·`.py`·`tokenizer_config.json`) 및 로컬 디렉터리 정적 보안/공급망 스캐너 | 구현됨 / 불필요 |
| `path_check.py` | 추적·스테이징 파일 내 하드코딩된 로컬 경로 검사 | 구현됨 / 불필요 |
| `scaffold.py` | 모델·이슈·실험 스캐폴딩(`init-model`, `add-issue`, `init-exp`) 및 저장소 정합성 검사(`check-repo`) | 구현됨 / 불필요 |
| `env.py` | `local/.env` 및 환경변수 설정 조회 헬퍼 | 구현됨 / 불필요 |
| `store.py` | `run_record.json` / `meta.json` → 재구축 가능한 SQLite 인덱스(`sync_runs`, `sync_models`, `query_runs`, `query_models`, `export_catalog_json`, `generate_models_index_md`) | 구현됨 / 불필요 |
| `report.py` | `raw/` → `design_template` `unit-a` JSON 자동 생성 + `export-html.mjs` 연동 빌드 (`ai-showcase-detail` 빌더는 **예정 (Planned)**) | 구현됨 / 불필요 (Node/pnpm) |
| `cli.py` | `optrec` CLI (`validate`, `sync`, `query`, `report`, `audit`, `check-paths`, `init-model`, `add-issue`, `init-exp`, `check-repo`) | 구현됨 / 불필요 |

## 3. `design_template` HTML 연동

- 기본 표 중심 비교·단발 실측: `unit-a` 스키마 생성 (`validateUnitACorrespondence` 규칙 준수)
- 이미지(DiT)·히트맵(SLM)·텍스트 비교·구간 분해 포함 실험: `ai-showcase-detail` 스키마 생성 (**예정 (Planned)** — `exp-setup`, `exp-metrics`, `exp-results` + `cards`/`diagram`)
- `DESIGN_TEMPLATE_DIR`(`--design-template-dir` 인자, 환경변수, 또는 `local/.env`의 `{{DESIGN_TEMPLATE_DIR}}`) 아래 `scripts/export-html.mjs`를 호출해 단일 파일 `report.html`을 출력한다.
