---
name: when-running-optimization-record
description: "When a user wants to onboard a new model or acceleration technique, design and run single or automated-loop GPU optimization benchmarks, debug failed or degraded optimization runs, build measurement or report code, or publish/update recipes and HTML reports in optimization_record, orchestrate the specialized agent team. Do not use for harness structural changes (use when-building-or-updating-project-harness), harness retrospectives (use when-evolving-project-harness), or generic requests lacking a model, technique, experiment, or deliverable target."
---

# Optimization Record 실행 시 (When Running Optimization Record)

로컬 CPU 개발과 원격/로컬 GPU 벤치마킹 전반에 걸쳐 5개 역할 팀(`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`)을 조율하며, 자동화된 최적화 사이클의 이벤트 루프 컨트롤러 역할을 수행한다.

## Phase 0. 요청 분류 및 재사용 확인

1. **트랙 식별**:
   - **Track A — 모델 / 기법 온보딩**: 아직 GPU 워크로드를 실행하지 않고 새 모델(`model_info.md`)이나 가속 기법(`techniques/<tech>.md`)을 조사한다.
   - **Track B — 단일 검증 실행**: 대상 GPU에서 특정 옵션 조합 1개를 실행하고 `raw/`를 캡처 및 검증한 뒤 실행 가능한 레시피 + `report.html`을 발행한다.
   - **Track C — 자동화 최적화 루프**: 명시적 중단 규칙이 포함된 `experiments/<exp_id>/design.md` 초안을 작성하고, GPU 사용 전 **1회** 사용자 승인을 받은 뒤 중단 규칙이 트리거될 때까지 `[design -> execute -> review -> iterate]` 자동 루프를 실행한다.
   - **Track D — 트러블슈팅 / 코드 유지보수**: 코어 측정/store/리포트 코드를 수정(`code-builder`)하거나 기존 실패 실험을 진단(`senior-reviewer` -> `gpu-runner`/`code-builder` -> `scribe`)한다.
2. **이전 실행 및 체크포인트 확인 (후속 및 부분 재실행)**:
   - 이전 `experiments/<exp_id>/raw/<run_id>/` 디렉터리를 절대 덮어쓰지 않는다. 새 시도는 새 `<run_id>` 또는 `<exp_id>`를 생성한다.
   - 중단된 루프를 재개할 때는 `experiments/<exp_id>/loop_state.json`을 읽고 기존 `raw/*/run_record.json` 파일과 `design.md` 중단 규칙을 확인한 뒤, 라운드 1부터 다시 시작하지 않고 미실행된 다음 라운드부터 이어간다.
   - 실행된 기록(`verified_run`, `analyzed`)과 미실행 또는 실패한 기록(`unverified_ref`, `oom`, `error`)을 구분한다.

## `senior-reviewer` 듀얼 모델 호출 규칙

`senior-reviewer`가 필요한 모든 시점(실행 전 설계, 에스컬레이션 디버깅, 실행 후 판정, 피어 교차 검증)에 적용한다:
1. **Primary (기본)**: 엄격한 읽기 전용 모드로 비대화형 Codex CLI를 실행한다:
   ```cmd
   codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s read-only -C "C:\Projects\optimization_record" "<정확한 파일 경로를 참조하는 프롬프트>"
   ```
   필요시 실행 전후 `git status`를 확인한다. `senior-reviewer`는 절대 파일을 수정하면 안 된다.
2. **Fallback**: 할당량, 인증 또는 사용 불가로 Codex CLI가 실패하면 Antigravity `senior-reviewer` 서브에이전트(`Model: "Gemini Carbon (High)"`)로 폴백하고 폴백 사유를 `review.md`에 기록한다. Codex 승인/샌드박스 플래그를 조용히 완화하지 않는다.
3. **피어 리뷰 / 교차 검증**: 중요한 아키텍처 선택, 모호한 근본 원인, 논란이 있는 품질 판정에는 Primary(Codex `gpt-6.3-astra` high)와 Antigravity `senior-reviewer`(`Gemini Carbon (High)`)를 **둘 다** 호출하고, 두 판정을 `review.md`에 종합한다.

## 트랙별 실행 흐름

### Track A — 모델 / 기법 온보딩
1. `.agents/skills/when-onboarding-model-or-technique/SKILL.md`와 함께 `researcher`(`Gemini Neon (Medium)`, 서브에이전트)에 위임한다.
2. 아키텍처/오프로드 제약이 미묘한 경우 선택적으로 `senior-reviewer`를 호출한다.
3. `scribe`(`Gemini Helium (Medium)`, 서브에이전트)에 위임해 `models/<model>/model_info.md` 또는 `techniques/<tech>.md`를 작성한다(테스트되지 않은 조합은 `unverified_ref`로 표시).

### Track B — 단일 검증 실행 (1라운드 루프)
1. 사용자와 대상 GPU, 모델, 옵션 조합을 확인한다(GPU/다운로드 승인이 필요하면 `experiments/<exp_id>/design.md`에 5줄 미니 설계 작성).
2. 새 코드나 레시피 파일이 필요하면 `code-builder`(`Gemini Neon (High)`, 로컬 CPU)에 위임하고 먼저 오프라인 테스트를 통과시킨다.
3. `.agents/skills/when-benchmarking-and-recording/SKILL.md`와 함께 `gpu-runner`(`Gemini Neon (Medium)`)에 위임해 1회 실행하고 `experiments/<exp_id>/raw/<run_id>/`에 저장한다.
4. 오프라인 스키마/근거 검증을 실행한 뒤 `senior-reviewer`를 호출해 `raw/` 일관성과 레시피 준비 상태를 검증한다.
5. `.agents/skills/when-publishing-recipes-and-reports/SKILL.md`와 함께 `scribe`(`Gemini Helium (Medium)`)에 위임해 `review.md` 저장, `report.html` 빌드, SQLite 동기화, `models/<model>/overview.md` 및 `recipes/` 업데이트를 수행한다.

### Track C — 자동화 최적화 루프 (Plan Gate -> Auto-Loop)
1. **Stage 1: 오프라인 설계 (`design.md`, GPU 비용 0)**:
   - `researcher`(모델/기법이 신규인 경우)와 `senior-reviewer`를 실행해 다음을 포함한 `experiments/<exp_id>/design.md`를 생성한다:
     - 대상 모델, GPU, 모드(`inference` 또는 `train`), 정렬된 후보 조합.
     - 명시적 **중단 규칙(Stop Rules)**: 성공 기준(Peak VRAM, throughput/latency, 품질 기준), 최대 라운드/최대 GPU 시간 예산, 정체 규칙(예: 2회 연속 개선폭 < 5% 시 중단).
     - 필수 `artifacts/`(DiT 이미지, SLM 히트맵/텍스트 출력, breakdown 프로파일) 및 예상 다운로드 크기.
2. **Plan Gate (필수 단일 사용자 승인)**:
   - `experiments/<exp_id>/design.md`를 사용자에게 제시하고, `gpu-runner`를 호출하거나 GPU를 프로비저닝하기 전에 **명시적 승인을 기다린다**.
3. **Stage 2: 자율 이벤트 루프 (승인된 예산 내 중간 중단 없음)**:
   - `experiments/<exp_id>/loop_state.json`(승인된 중단 규칙, 라운드 카운터, 최고 실행 ID, 실패 횟수)을 초기화한다.
   - 중단 규칙이 트리거될 때까지 반복한다:
     1. **준비**: 다음 후보에 코드/레시피 업데이트가 필요하면 `code-builder`(로컬 CPU)를 호출하고 오프라인 테스트를 통과시킨다.
     2. **실행**: `gpu-runner`를 호출해 대상 GPU에서 후보를 실행하고 `experiments/<exp_id>/raw/r<N>_<tag>/` 저장 + `loop_state.json` 업데이트를 수행한다.
     3. **리뷰 및 결정**: `senior-reviewer`(Primary Codex `gpt-6.3-astra` high; Carbon High fallback/교차 검증)를 호출해 `raw/`와 아티팩트를 평가하고 루프 판정을 반환받는다:
        - `stop_goal_met` -> 루프 종료
        - `stop_plateau` -> 루프 종료 (K라운드 동안 유의미한 개선 없음)
        - `stop_blocked` -> 루프 종료 (사용자 조치가 필요한 외부 차단 요인)
        - `continue_loop` -> 라운드 예산이 남아 있으면 정확한 다음 후보/수정 지정, 아니면 루프 종료(`stop_budget_reached`).
4. **Stage 3: 발행**:
   - `scribe`(`Gemini Helium (Medium)`)에 위임해 `experiments/<exp_id>/review.md` 작성, `report.html` 생성, SQLite 동기화, `models/<model>/overview.md`, `recipes/`, `issues.md`(실패/OOM 라운드용), `techniques/<tech>.md`(메커니즘 발견 시)를 업데이트한다.
   - 최종 요약, 중단 사유, 최고 레시피 경로, `report.html` 링크를 사용자에게 보고한다.

### Track D — 트러블슈팅 / 코드 유지보수 / 문서-코드 정합성
- **코드/store/리포트 변경**: `code-builder`(`Gemini Neon (High)` 또는 소규모 편집은 `Medium`)에 위임하고 오프라인 테스트를 실행하며, 중요 변경 또는 **문서 ↔ 설계/코드 정합성 리뷰**(`docs/`, `models/`, `README.md`, `src/` 일관성 검증)에는 `senior-reviewer`를 호출한다.
- **실패한 실행 디버깅**: 기존 `raw/` 로그와 코드에 대해 `senior-reviewer` 호출 -> `code-builder` 또는 `gpu-runner`로 수정 적용 -> `scribe`를 통해 `models/<model>/issues.md`에 근본 원인 기록.

## 오류 처리 및 에스컬레이션 정책

- **일시적 런타임 오류**: 일시적임이 확인된 경우(예: 네트워크 순단, 캐시 디렉터리 누락) `gpu-runner`가 1회 재시도할 수 있다.
- **2–3회 실패 에스컬레이션**: `code-builder` 또는 `gpu-runner`가 동일한 유형의 실패(OOM, 커널 크래시, 품질 붕괴, 테스트 실패)를 2–3회 겪으면 재시도를 중단하고 즉시 전체 로그와 설정 스냅샷을 `senior-reviewer`에 에스컬레이션한다.
- **강제 외부 차단 요인**: GPU 할당 실패, 인증/할당량 만료, 필수 권한 거부 시 루프를 즉시 중단하고 `loop_state.json`을 저장한 뒤 제어 수단을 우회하지 않고 정확한 원인을 사용자에게 보고한다.
- **데이터 무결성**: 실패한 실행(`status: "oom"` 또는 `"error"`)을 `raw/`에 보존하고 필터링 전에 기록한다. `null`을 `0`으로 대체하지 않는다.

## 데이터 전달 규칙

- 에이전트 인계는 `experiments/<exp_id>/`(`design.md`, `loop_state.json`, `raw/<run_id>/`, `review.md`, `notes.md`, `report.html`)와 `reviews/<YYYY-MM-DD>_<topic>.md` 아래의 파일 기반으로 유지한다.
- `.agents/agents/` 및 `.agents/skills/`의 영어 원본을 한국어 동반 문서(`docs/harness_kr/`)와 깔끔하게 분리해 유지한다.

## 테스트 시나리오

- **정상 흐름 (Track C)**: 사용자가 ComfyUI로 DiT 모델의 가장 빠른 L4 24GB 설정을 찾아달라고 요청한다. `researcher` + `senior-reviewer`가 중단 규칙(최대 3라운드, VRAM <= 22 GB, 이미지 품질 비교)을 포함한 `experiments/<id>/design.md` 초안을 작성한다. 사용자가 1회 승인한다. `gpu-runner`가 라운드 1–2를 실행하고, `senior-reviewer`(Codex `gpt-6.3-astra` high)가 라운드 2에서 `stop_goal_met`을 발행하며, `scribe`가 `report.html`, `review.md`, `models/<model>/overview.md`, `recipes/`를 발행한다.
- **오류 흐름 (에스컬레이션 및 폴백)**: 라운드 2 중 `gpu-runner`가 CUDA OOM을 2회 반복 발생시킨다. 오케스트레이터는 재시도를 중단하고 로그를 `senior-reviewer`에 에스컬레이션한다. Codex CLI에서 할당량 오류가 발생하자 오케스트레이터는 Antigravity `senior-reviewer`(`Gemini Carbon (High)`)로 폴백하고 폴백을 `review.md`에 기록한 뒤, 남은 예산 내에서 진단된 오프로드 수정을 적용하거나 `loop_state.json` 및 `raw/` 로그를 보존한 채 `stop_blocked`로 중단한다.
