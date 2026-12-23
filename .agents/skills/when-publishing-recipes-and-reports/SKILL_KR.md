---
name: when-publishing-recipes-and-reports
description: "When verified raw experiment runs and senior-reviewer verdicts are ready to be turned into HTML reports (report.html), SQLite catalog entries, runnable model recipes (models/<model>/recipes/), concise GPU summary tables (overview.md), issue logs (issues.md), or technique cards (techniques/<tech>.md), follow this procedure. Do not use for running GPU workloads (use when-benchmarking-and-recording) or unverified web research (use when-onboarding-model-or-technique)."
---

# 레시피 및 리포트 발행 시 (When Publishing Recipes and Reports)

수치를 날조하거나 왜곡하지 않고, 검증된 `experiments/<exp_id>/raw/` 측정치와 `senior-reviewer` 출력을 간결하고 즉시 재사용 가능한 레시피와 자체 완결형 시각적 HTML 리포트로 변환한다.

## 1. 발행 전 입력 검증

1. 대상의 모든 실행에 유효한 `experiments/<exp_id>/raw/<run_id>/run_record.json`이 있는지 확인한다.
2. `senior-reviewer` 판정이 있는지 확인한다(설정을 `models/<model>/recipes/`와 `overview.md`에 검증됨으로 승격하려면 `confirmed` 필요).
3. `unverified_ref`, `oom`, 또는 `error` 실행을 검증된 레시피 행으로 절대 승격하지 않는다. 확인된 실패 근본 원인은 대신 `models/<model>/issues.md`로 보낸다.

## 2. 리뷰 저장 및 중간 계층 빌드 (`experiments/<exp_id>/`)

1. `senior-reviewer` 출력을 원문 그대로/구조화해 `experiments/<exp_id>/review.md`(실행 전 또는 교차 모델 리뷰는 `reviews/<YYYY-MM-DD>_<topic>.md`)에 저장한다.
2. `optrec` CLI를 통해 `experiments/<exp_id>/raw/`에 대해 결정적 리포트 생성기와 SQLite store 동기화를 실행한다(수동 HTML 작성 불필요):
   ```cmd
   uv run optrec validate experiments/<exp_id>
   uv run optrec sync --runs-root experiments --db local/runs.sqlite
   uv run optrec report experiments/<exp_id>
   ```
   - `optrec report`는 `experiments/<exp_id>/report_config.json`(`design_template`의 `unit-a` 또는 `ai-showcase-detail` 스키마 준수)을 생성하고 `{{DESIGN_TEMPLATE_DIR}}/scripts/export-html.mjs`(`--design-template-dir`, `DESIGN_TEMPLATE_DIR` 환경 변수 또는 `local/.env`로 해석)를 호출해 검증 및 독립 실행형 `experiments/<exp_id>/report.html`을 출력한다.
   - 단일 실행(레코드 `1`개): 지표, raw 링크, 캡처된 아티팩트가 포함된 단일 실행 관측 표(`관측 대상`)를 출력한다.
   - 다중 실행(레코드 `>= 2`개): 속도 향상/VRAM/상태 열과 `label`별로 매칭된 `artifacts/` 링크가 포함된 비교 표(`조작 대상`)를 출력한다.
   - 더 풍부한 서술적 맥락(`notes.md`, `review.md`)이나 시각적 아티팩트 비교 블록(`ai-showcase-detail`)이 필요하면 `report_config.json`을 보강하고 `export-html.mjs`를 다시 실행한다.
3. `report.html`이 `raw/...`에 대한 상대 링크를 사용하고 로컬 절대 경로나 시크릿을 포함하지 않는지 확인한다.

## 3. 최상위 재사용 가능 자산 발행 (`models/` 및 `techniques/`)

1. **실행 가능한 레시피 (`models/<model_id>/recipes/<gpu>_<profile>.*`)**:
   - 다른 프로젝트가 추측 없이 바로 도입할 수 있도록 버전/커밋이 고정된 검증된 실행 스크립트, JSON/YAML 설정 또는 ComfyUI 워크플로우 JSON을 내보낸다.
2. **간결한 모델 개요 (`models/<model_id>/overview.md`)**:
   - 짧고 훑어보기 쉽게 유지한다:
     - GPU별 검증된 요약 표(`GPU | Status | Engine & Combo | Peak VRAM | Speed | Quality | Recipe | Report HTML`).
     - GPU별 최상위 검증 레시피의 복사-붙여넣기 / 파일 경로 빠른 시작.
     - 1–3줄 주의사항(OOM 트리거, 필수 커밋/버전).
   - 산문을 중복하거나 무거운 이미지를 삽입하지 말고 `model_info.md`, `issues.md`, `experiments/<exp_id>/report.html`로 링크한다.
3. **이슈 및 기법 카드 (해당 시)**:
   - 다음 범위 규칙에 따라 확인된 런타임/최적화 실패 진단 및 우회 방법을 `models/<model_id>/issues.md`에 추가한다:
     - **포함(Include)**: OOM 및 메모리 한계(VRAM, Host RAM, KV cache, offload); GPU 아키텍처 / SM 연산 능력 / 실효 VRAM 한계; 커널, 엔진, 커스텀 노드 및 CUDA/라이브러리 버전 충돌; 클라우드/플랫폼 제약(Colab/RunPod cgroup RAM, FUSE 프리페치, 임시 캐시 경로); 양자화/가속 속도 저하 또는 품질 붕괴; 로딩, 파서 및 서빙 플래그 함정(`max_model_len`, `finish_reason=length` 잘림); **보안 및 공급망 차단 목록 사고**(침해/악성 HF 저장소, pickle `.pkl`/`.bin` 위험, 변조된 `.py` 또는 `chat_template`, 침해된 커스텀 노드/패키지 및 안전한 고정 대안).
     - **제외(Exclude)**: 태스크별 벤치마크 문제 오답, 채점 감점 또는 모델 본연의 지능 한계(예: 특정 수학 경시 문제 오답), 일회성 네트워크 순단 및 오타.
   - `analyzed` 실험에서 새 메커니즘 통찰, 민감도 한계 또는 조합 충돌이 밝혀지면 `report.html`로 직접 링크하며 `techniques/<tech_id>.md`를 업데이트한다.
4. **루트 인덱스 (`README.md`)**:
   - 업데이트된 `models/<model_id>/overview.md` 링크와 함께 최상위 Model × GPU 상태 인덱스 표를 업데이트한다.

## 4. 저장소 위생

- Git으로 추적하는 아티팩트는 가볍게 유지한다(JSON, Markdown, SVG, 압축된 대표 비교 이미지). 대용량 raw 프로파일러 트레이스(`nsys`, `torch.profiler`), 비압축 이미지 덤프, 대용량 동영상은 `.gitignore`로 제외 상태를 유지한다.

## 완료 기준

- `experiments/<exp_id>/report.html`과 `review.md`가 존재하며 `raw/*/run_record.json` 수치와 정확히 일치한다.
- SQLite 인덱스 동기화가 검증 오류 없이 성공한다.
- `models/<model_id>/overview.md`와 `recipes/`가 `verified_run` / `analyzed`와 `unverified_ref`를 명확히 구분한다.
- 발행된 문서나 HTML에 시크릿, 자격 증명 또는 로컬 머신 경로가 나타나지 않는다.
