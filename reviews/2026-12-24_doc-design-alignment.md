# Doc ↔ Design/Code Alignment Review (Dual-Model Cross-Check)

- **검토일**: 2026-12-24
- **대상**: `optimization_record` (하네스 규칙 · 운영 코드/테스트 버그 · 설계 문서 정합성)
- **범위 메모**: 과거 이관된 `experiments/*/raw/` 및 `models/*` 개별 수치·레시피 노이즈는 본 보고서 범위에서 제외하고, **하네스 경계 규칙, 운영 코드/테스트 결함, 설계·상태 문서 정합성** 항목만 유지함.
- **리뷰어 구성**:
  - **Primary (GPT)**: Codex CLI `gpt-6.3-astra` (`model_reasoning_effort="high"`, read-only)
  - **Peer Cross-Check (Carbon)**: Antigravity `senior-reviewer` 서브에이전트 (`Gemini Carbon (High)`, read-only)
- **조치 상태**: 본 라운드에서 하네스 경계 규칙, 설계·상태 문서, 깨진 링크, `model_id_aliases` 메타데이터 및 관련 운영 코드/테스트 수정이 반영됨(하단 표 참조).

---

## 1. 검토 범위 판정 (Initial Verdict)

**`refuted` → 본 라운드 수정 반영 중 (Remediation Applied)**

- **GPT / Carbon 공통 합의**: 코어 패키지 구조, 기본 스키마 검증, 로컬 경로 검사, 스킬 `SKILL.md` ↔ `SKILL_KR.md` 동기화는 양호하나, **하네스 역할·상태 경계 충돌, 러너/역직렬화/SQLite/리포트 코드·테스트 결함, 설계 문서-구현 괴리**가 확인되어 수정이 필요했음.

---

## 2. 핵심 지적 및 조치 현황

### 2.1 양 모델 공통 합의 (Consensus Findings)

| ID | 심각도 | 핵심 문제 | 관련 위치 |
|---|---|---|---|
| **A-04** | **Critical** | **`store.py:query_models()` 단일 `model_id` 완전일치 조인 누락**: `meta.json`에 FP8 ID만 등록되어 BF16 변형 ID(`Qwen/Qwen4-35B-A3B`)가 카탈로그 집계에서 누락됨. `specs.py` 내장 `model_id` 접두사 정합성 필요. | `src/optimization_record/store.py`, `src/optimization_record/specs.py`, `models/qwen4_35b_a3b/meta.json` |
| **A-06** | **Major** | **`docs/architecture.md` ↔ 실제 구현 괴리**: 미구현 타입(`HardwareSpec`, `Provenance`, `OptimizationCombo`, `BackendAdapter`), 미구현 YAML 로드, 미구현 `ai-showcase-detail` 리포트 빌더가 구현된 것처럼 기술됨. 반면 실제 존재하는 `runners/`, `quality/`, `audit.py`, `path_check.py`, `scaffold.py`, `env.py`, `backends/vllm.py`와 CLI 6개 서브커맨드는 누락. | `docs/architecture.md`, `src/optimization_record/` |
| **A-07** | **Major** | **필수/파생 스키마 계약 및 SQLite 컬럼 누락**: `active_ms`, `platform_overhead_ms`는 `@property` 파생 속성인데 문서가 JSON 필수/기록 필드로 기술(`latency_ms`는 표에서 누락). `store.py`는 `stages`, `platform_overhead_ms`, `input_tokens`, `error_message`를 누락. | `docs/metrics_guideline.md`, `src/optimization_record/schema.py`, `src/optimization_record/store.py` |
| **A-08** | **Major** | **`plan/status.md` 구버전 및 M0/M1 구분 미흡**: "스킬 4개", "M0 진행 중"으로 실제(스킬 5개, 코어·보조 모듈 구현 완료)와 불일치. 과거 이관 기준선 데이터와 신규 M1 종단간 실측 검증 구분 필요. | `plan/status.md` |
| **A-09** | **Major** | **HTML 리포트 지표 누락**: `report.py`가 고정 4열만 렌더링해 품질 저하 구분, 동시성 처리량(`conc8_tok_per_s`), `s_per_step`/`s_per_fwd` 등이 누락됨. | `src/optimization_record/report.py` |

---

### 2.2 모델별 단독 포착 항목 (Unique Findings)

#### GPT 단독 포착 (실행 재현·코드·테스트·하네스 규칙)
1. **[Critical] `runners/comfyui.py` 실패 실행을 `ok (verified_run)`으로 기록**: `/history`에 `prompt_id`만 뜨면 `status_str="error"`, `completed=False`, 출력 0개여도 `status="ok"`, `record_level="verified_run"`으로 기록. `runners/http_server.py`도 예외·OOM·timeout 시 실패 `run_record.json`을 남기지 않음.
2. **[Major] 호환성 테스트가 미래 `pipeline` 기록 추가를 차단**: `tests/test_schema_backends.py`의 `test_existing_experiment_run_records_load_backward_compatible()`가 저장소 전체 실험에 `execution_scope == "standalone"`과 `stages == []`를 강제함.
3. **[Major] `store.py:sync_runs()` 고아 레코드 미정리 및 `report.py` `unverified_ref` 오표기**: `sync_runs()`가 upsert만 수행해 삭제/이동된 원본이 SQLite에 잔존. `report.py`는 `unverified_ref` 입력에도 제한사항에 `단발 실측(verified_run)`을 고정 출력.
4. **[Minor] Harness 내부 경계 규칙 충돌**: `design.md` 작성 담당(`researcher`, `senior-reviewer`)이 둘 다 read-only, `gpu-runner`의 `loop_state.json` 쓰기 경로 미명시, `stop_budget_reached`가 `senior-reviewer.md` 반환값 목록에서 누락, 단일 실행 승인 문구 불일치.

#### Carbon 단독 포착 (역직렬화·링크·UX 세부 결함)
1. **[Critical] `RunRecord.load()` `TypeError` 충돌 위험**: `schema.py`가 `cls(**data)`를 그대로 호출하므로, 문서 지침대로 `active_ms` 또는 `platform_overhead_ms`가 JSON에 포함되면 `optrec validate/sync/report/check-repo` 전체가 실패.
2. **[Major] `docs/reference/engines/` 깨진 내부 링크**: `comfyui_weights_ref.md`·`comfyui_nodes_ref.md`가 존재하지 않는 `WEIGHTS.tsv`, `NODES.md`를 참조.
3. **[Major] `runners/` 기능 간극**: `http_server.py` 비스트리밍 단발 호출(`ttft_ms`/`tpot_ms` 미측정), `comfyui.py` `"images"` 전용 수집 및 `seconds_per_image` 미분할.
4. **[Minor] `local/.env.example`의 `RUNS_DB_PATH` 미연동**: `cli.py`가 `local/runs.sqlite` 하드코딩.
5. **[Minor] `diagnose_bottlenecks()` DiT `batch_one_idle_risk` 오탐**: `architecture_family == "dit"` 구분 없이 `batch_size == 1` 경고 출력.
6. **[Minor] `ARTIFACT_KINDS` 문서 누락(`plot`, `data`) 및 `report.html` `<title>` 고정**.

---

### 2.3 교차 검증으로 걸러낸 오탐 (Discrepancy Resolved)

- **Carbon M6 (오탐 — 기각)**: `docs/harness_kr/agents/{code-builder,gpu-runner,researcher,scribe,senior-reviewer}_KR.md` 5개 파일은 모두 정상 존재함이 확인됨.

---

## 3. 본 라운드 적용 내역 (Applied in This Round)

### 문서 · 하네스 · 메타데이터 (`scribe`)
- **하네스 경계 규칙**:
  - `.agents/skills/when-running-optimization-record/SKILL.md`: Track C 1단계에서 `researcher`·`senior-reviewer`는 read-only로 `design.md` 초안을 작성하고 `scribe` 또는 오케스트레이터가 저장함을 명시.
  - `.agents/agents/gpu-runner.md`: 쓰기 허용 범위에 `experiments/<exp_id>/loop_state.json` 명시.
  - `.agents/agents/senior-reviewer.md`: auto-loop Verdict 목록에 `stop_budget_reached` 추가.
  - `.agents/skills/when-benchmarking-and-recording/SKILL.md`: 단일 실행 승인 문구 정렬 및 `artifacts/` 종류에 `plot`, `data` 추가.
- **설계 · 상태 문서**:
  - `docs/architecture.md`: 미구현 항목(**예정 (Planned)**) 구분, 실제 구현 모듈(`runners/`, `quality/`, `audit.py`, `path_check.py`, `scaffold.py`, `env.py`, `backends/vllm.py`) 및 CLI 10개 서브커맨드 반영.
  - `docs/metrics_guideline.md`: `latency_ms`(필수 저장) vs `active_ms`·`platform_overhead_ms`(파생 속성) 구분 명시, `ARTIFACT_KINDS`에 `plot`, `data` 추가.
  - `plan/status.md`: 스킬 5개, 구현 완료 모듈 반영 및 과거 이관 기준선 데이터 vs M1 신규 종단간 GPU 실측 구분.
  - `docs/reference/engines/comfyui_weights_ref.md`, `comfyui_nodes_ref.md`: `NODES.md` → `comfyui_nodes_ref.md` 수정 및 `WEIGHTS.tsv` 미수록 안내로 교체.
- **카탈로그 메타데이터**:
  - `models/qwen4_35b_a3b/meta.json`: `"model_id_aliases": ["Qwen/Qwen4-35B-A3B"]` 추가.

### 운영 코드 · 테스트 (`code-builder` 병행 트랙)
- `runners/` 오류·OOM 처리, `schema.py` 파생 키 방어 로드 및 DiT 병목 진단, `store.py` alias 조인·고아 레코드 정리·추가 컬럼, `report.py` 지표·`unverified_ref`·`<title>` 보강, `cli.py` `RUNS_DB_PATH` 연동, `tests/test_schema_backends.py` fixture 기반 호환성 테스트 전환은 별도 `code-builder` 라운드에서 반영·검증함.
