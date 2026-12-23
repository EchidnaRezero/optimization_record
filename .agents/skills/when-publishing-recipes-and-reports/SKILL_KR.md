---
name: when-publishing-recipes-and-reports
description: "When verified raw experiment runs and senior-reviewer verdicts are ready to be turned into HTML reports (report.html), SQLite catalog entries, runnable model recipes (models/<model>/recipes/), concise GPU summary tables (overview.md), issue logs (issues.md), or technique cards (techniques/<tech>.md), follow this procedure. Do not use for running GPU workloads (use when-benchmarking-and-recording) or unverified web research (use when-onboarding-model-or-technique)."
---

# 레시피 및 리포트 발행 시 (When Publishing Recipes and Reports)

결정적 `optrec` CLI 명령을 사용해 검증된 raw 측정치와 `senior-reviewer` 출력을 발행한다 — HTML을 수동 작성하거나 수치를 날조하지 않는다.

## 1. 사전 조건

- 대상의 모든 실행에 검증된 `experiments/<exp_id>/raw/<run_id>/run_record.json`이 있다.
- 조합을 `models/<model>/recipes/`와 `overview.md`에 검증됨으로 승격하려면 `senior-reviewer` 판정(`confirmed`)이 필요하다. `unverified_ref`, `oom`, `error` 실행은 절대 승격하지 않는다.

## 2. 리뷰 저장, HTML 빌드 및 카탈로그 동기화

1. `senior-reviewer` 출력을 `experiments/<exp_id>/review.md`(또는 `reviews/<YYYY-MM-DD>_<topic>.md`)에 저장한다.
2. 결정적 빌드/동기화 파이프라인을 실행한다(`{{DESIGN_TEMPLATE_DIR}}`는 `--design-template-dir`, 환경 변수 또는 `local/.env`에서 해석):
   ```cmd
   uv run optrec validate experiments/<exp_id>
   uv run optrec report experiments/<exp_id>
   uv run optrec sync
   ```

## 3. 최상위 자산 업데이트 (`models/` 및 `techniques/`)

- **레시피 (`models/<key>/recipes/`)**: 고정된 실행 스크립트 / JSON / 워크플로우를 내보낸다(개인 시크릿 또는 비공개 프롬프트 제외).
- **개요 (`models/<key>/overview.md`)**: 간결하게 유지한다(GPU 표, 레시피/리포트 링크, 1–3줄 주의사항). 요약/상태가 변경되면 `models/<key>/meta.json`을 업데이트한 뒤 `uv run optrec sync`를 재실행해 `models/index.md`를 갱신한다.
- **이슈 (`models/<key>/issues.md`)**: 카테고리와 형식이 강제되도록 항상 CLI를 사용한다:
  ```cmd
  uv run optrec add-issue <key> --category <oom|gpu-kernel|cloud|accel-regression|loading-parser|security> --title "..." --symptom "..." --cause "..." --fix "..." [--env "..."] [--evidence "..."]
  ```
  태스크별 벤치마크 실패나 모델 지능 한계(예: 수학 문제 오답)는 *제외*한다.
- **기법 (`techniques/<tech_id>.md`)**: `analyzed` 실행에서 메커니즘 통찰이나 충돌이 확립된 경우에만 `report.html`을 링크하며 업데이트한다.

## 4. 최종 무결성 게이트

```cmd
uv run optrec check-repo --root .
```
