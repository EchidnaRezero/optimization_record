---
name: when-running-optimization-record
description: "When a user wants to onboard a new model or acceleration technique, design and run single or automated-loop GPU optimization benchmarks, debug failed or degraded optimization runs, build measurement or report code, or publish/update recipes and HTML reports in optimization_record, orchestrate the specialized agent team. Do not use for harness structural changes (use when-building-or-updating-project-harness), harness retrospectives (use when-evolving-project-harness), or generic requests lacking a model, technique, experiment, or deliverable target."
---

# Optimization Record 실행 시 (When Running Optimization Record)

`.agents/agents/<role>.md`에 정의된 각 역할의 모델 및 실행 설정을 사용해 5개 역할 팀(`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`)을 조율한다.

## Phase 0. 요청 분류 및 재사용 확인

1. **트랙 식별**:
   - **Track A — 온보딩**: 오프라인으로 새 모델(`model_info.md`)이나 기법(`techniques/<tech>.md`)을 문서화한다.
   - **Track B — 단일 검증 실행**: 대상 GPU에서 승인된 옵션 조합 1개를 실행하고 `raw/`를 캡처 및 검증한 뒤 레시피 + `report.html`을 발행한다.
   - **Track C — 자동화 최적화 루프**: 중단 규칙이 포함된 `experiments/<exp_id>/design.md` 초안을 작성하고, GPU 사용 전 **1회** 사용자 승인을 받은 뒤 중단 규칙이 트리거될 때까지 `[prepare -> execute -> review -> iterate]`를 실행한다.
   - **Track D — 코드 / 디버깅 / 문서-코드 정합성**: `src/`/`tests/` 유지보수(`code-builder`), 실패한 실행 디버깅(`senior-reviewer` -> `gpu-runner`/`code-builder`), 또는 `docs/`, `models/`, `src/` 전반의 정합성 감사(`senior-reviewer`).
2. **재사용 및 체크포인트**:
   - 이전 `experiments/<exp_id>/raw/<run_id>/` 디렉터리를 절대 덮어쓰지 않는다.
   - 중단된 루프를 재개할 때는 `experiments/<exp_id>/loop_state.json`을 읽고 미실행된 다음 라운드부터 이어간다.

## `senior-reviewer` 호출

`.agents/agents/senior-reviewer.md`에 정의된 기본 읽기 전용 CLI 및 폴백/교차 검증 정책을 따른다. `senior-reviewer`가 저장소 파일을 직접 편집하지 않도록 하고, 오케스트레이터는 반환된 출력을 `scribe`에게 자동으로 전달해 `experiments/<exp_id>/design.md`, `experiments/<exp_id>/review.md` 또는 `reviews/<YYYY-MM-DD>_<topic>.md`에 저장한다(수동 중간 단계 불필요). 일반 리뷰 요청의 경우 `docs/direction.md`를 기준으로 삼고 `senior-reviewer.md`의 리뷰 블랙리스트(실행/결정에 실질적 영향이 있는 항목만)를 적용한다.

## 트랙별 실행 흐름

### Track A — 온보딩
1. `.agents/skills/when-onboarding-model-or-technique/SKILL.md`와 함께 `researcher`에 위임한다.
2. 미묘한 로딩 또는 오프로드 제약이 있는 경우 선택적으로 `senior-reviewer`에게 자문한다.
3. `scribe`에 위임해 `optrec init-model`로 스캐폴딩하고 `model_info.md` 또는 `techniques/<tech>.md`를 작성한 뒤 `optrec sync`를 실행한다.

### Track B — 단일 검증 실행
1. GPU 실행 전 사용자와 대상 GPU, 모델, 옵션 조합을 확인한다.
2. 코드 또는 레시피 변경이 필요하면 `code-builder`(로컬 CPU)에 위임하고 먼저 `uv run pytest`를 통과시킨다.
3. `.agents/skills/when-benchmarking-and-recording/SKILL.md`와 함께 `gpu-runner`에 위임해 감사, 실행 및 `raw/<run_id>/` 캡처를 수행한다.
4. `senior-reviewer`를 호출해 `raw/` 일관성과 레시피 준비 상태를 검증한다.
5. `.agents/skills/when-publishing-recipes-and-reports/SKILL.md`와 함께 `scribe`에 위임해 `review.md` 저장, `report.html` 빌드, `optrec sync` 실행, `overview.md` 및 `recipes/` 업데이트를 수행한다.

### Track C — 자동화 최적화 루프 (Plan Gate -> Auto-Loop)
1. **오프라인 설계 및 교차 모델 리뷰**: `optrec init-exp`를 실행하고, `researcher`(필요시)와 `senior-reviewer` 모델 하나(`GPT` 또는 `Carbon`, 읽기 전용)가 `design.md`(3축 계획: 정량적 지표, 정성적 아티팩트, 작업 레퍼런스 정상 범위, 그리고 후보 및 중단 규칙) 초안을 작성하도록 한 뒤, 반대 모델(`GPT` ↔ `Carbon`)로 **교차 모델 설계 리뷰**를 실행하고 Plan Gate 전에 `scribe`에 위임해 최종 `experiments/<exp_id>/design.md`를 저장한다.
2. **Plan Gate**: `design.md`를 사용자에게 제시하고 `gpu-runner`를 호출하기 전에 **명시적 승인을 기다린다**.
3. **자율 루프**: **자동 루프 제어 판정(Auto-Loop Control Verdict)**(`stop_goal_met`, `stop_plateau`, `stop_budget_reached`, `stop_blocked`)이 루프를 중단할 때까지 반복한다:
   - `code-builder`(코드/레시피 준비가 필요한 경우에만) -> `gpu-runner`(라운드 실행, `raw/` 저장, `loop_state.json` 업데이트) -> `senior-reviewer`(`raw/` 및 아티팩트 평가; 자동 루프 제어 판정 + 다음 후보를 발행하며, `stop_*` 신호를 발행할 때는 최종 **근거 / 레시피 승격 판정(Evidence / Recipe Promotion Verdict)**: `confirmed` | `refuted` | `uncertain`도 **함께** 발행).
4. **발행**: `scribe`에 위임해 `review.md` 작성, `report.html` 빌드, SQLite/`models/index.md` 동기화, `overview.md`, `recipes/`(승격 판정이 `confirmed`인 경우에만), `issues.md`(`optrec add-issue` 사용) 업데이트 및 최종 요약 보고를 수행한다.

### Track D — 코드 / 디버깅 / 문서-코드 정합성
- **코드 변경**: `code-builder` -> `uv run pytest` -> `senior-reviewer`(중요 변경 또는 문서 ↔ 설계/코드 정합성 감사 시).
- **디버깅**: `senior-reviewer`가 `raw/` 로그로 진단 -> `code-builder` 또는 `gpu-runner`가 수정 적용 -> `scribe`가 `optrec add-issue`로 근본 원인 기록.

## 오류 처리 및 에스컬레이션

- `gpu-runner`는 일시적임이 확인된 런타임 오류에 대해 1회 재시도할 수 있다.
- 동일한 유형의 실패(OOM, 커널 크래시, 품질 붕괴, 테스트 실패)가 2–3회 반복되면 재시도를 중단하고 로그/설정을 `senior-reviewer`에 에스컬레이션한다.
- 강제 외부 차단 요인(GPU 사용 불가, 할당량/인증 실패, 권한 거부)이 발생하면 즉시 중단하고 `loop_state.json`을 저장한 뒤 사용자에게 보고한다.
- 값을 날조하지 않고 실패한 실행(`status: "oom"` 또는 `"error"`)을 `raw/`에 보존한다.

## Git 소유권

워커 에이전트(`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`)는 `git commit` 또는 `git push`를 실행하면 안 된다. 오케스트레이터만 `optrec check-repo` 통과 후 사용자 요청 시 커밋 및 푸시한다.

## 테스트 시나리오

- **정상 흐름 (Track C)**: 중단 규칙이 포함된 `design.md` 초안 작성 -> 사용자 1회 승인 -> `gpu-runner` 라운드 실행 -> `senior-reviewer`가 `stop_goal_met` 발행 -> `scribe`가 `report.html`, `review.md`, `overview.md`, `recipes/` 발행.
- **오류 흐름 (에스컬레이션 및 폴백)**: `gpu-runner`에서 반복 OOM 발생 -> 오케스트레이터가 `senior-reviewer`에 에스컬레이션 -> 기본 리뷰어 CLI를 사용할 수 없는 경우 오케스트레이터가 `.agents/agents/senior-reviewer.md`에 설정된 폴백을 사용하고 폴백 사유를 `review.md`에 기록하며, 차단 시 `loop_state.json`을 보존한 채 깔끔하게 중단.
