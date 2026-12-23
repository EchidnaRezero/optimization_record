# Architecture — optimization_record

## 1. 계층 구조

```text
[1. Spec & Plan (Offline CPU)]       [2. Execution & Probe (GPU)]          [3. Record, Store & Report (Offline CPU)]
ModelSpec + OptimizationCombo   ──▶  HardwareProbe (NVML/psutil/time) ──▶  raw/<run>/run_record.json (SSOT)
Backend Plan Builder                 + BackendAdapter (http/comfyui/       ├── SQLite Index (store.py)
  (vllm, cli, comfyui, pytorch)        cli/inprocess)                      └── design_template JSON -> report.html
```

## 2. 패키지 구성 (`src/optimization_record/`)

| 모듈 | 역할 | GPU 필요 여부 |
| --- | --- | --- |
| `schema.py` | `RunRecord`, `EngineInfo`, `HardwareSpec`, `TechniqueEntry`, `ArtifactRef`, `Provenance`, 병목 진단(`diagnose_bottlenecks`) | 불필요 |
| `specs.py` | 아키텍처 무관 `ModelSpec` 레지스트리 (JSON/YAML 로드 및 내장 스펙, `xai_slm.adapters` 의존성 제거) | 불필요 |
| `probes.py` | 외부 공통 `HardwareProbe` (시간·RAM·NVML VRAM 선택 폴링, 미설치 환경 안전 폴백) | 선택 |
| `backends/` | `http_server` (`vllm` Plan 빌더 이관·확장), `cli_runner` (`llama.cpp`/`strata`/`torchrun` 등), `comfyui` (워크플로우 스냅샷 Plan) | Plan 빌드 불필요 |
| `store.py` | `run_record.json` → 재구축 가능한 SQLite 인덱스(`sync_runs`, `query_runs`, `export_catalog_json`) | 불필요 |
| `report.py` | `raw/` → `design_template` (`unit-a` / `ai-showcase-detail`) JSON 자동 생성 + `export-html.mjs` 연동 빌드 | 불필요 (Node/pnpm) |
| `cli.py` | `optrec` CLI (`validate`, `sync`, `query`, `report`) | 불필요 |

## 3. `design_template` HTML 연동

- 기본 표 중심 비교·단발 실측: `unit-a` 스키마 생성 (`validateUnitACorrespondence` 규칙 준수)
- 이미지(DiT)·히트맵(SLM)·텍스트 비교·구간 분해 포함 실험: `ai-showcase-detail` 스키마 생성 (`exp-setup`, `exp-metrics`, `exp-results` + `cards`/`diagram`)
- `DESIGN_TEMPLATE_DIR`(`--design-template-dir` 인자, 환경변수, 또는 `local/.env`의 `{{DESIGN_TEMPLATE_DIR}}`) 아래 `scripts/export-html.mjs`를 호출해 단일 파일 `report.html`을 출력한다.
