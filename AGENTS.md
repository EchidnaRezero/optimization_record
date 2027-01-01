# Agent Instructions — optimization_record

## Environments (Non-Service Git Project)

- **Development & Offline Testing**: Local Windows PC (CPU) with `uv`.
- **Runtime & GPU Measurement**: Remote GPU environments (Colab CLI, cloud SSH GPU servers) or explicitly requested local GPU.

## Experiment vs Issue Boundary

| 구분 | 해당 상황 | 처리 방식 |
| --- | --- | --- |
| **실험 (`experiments/<exp_id>/`)** | 계획대로 실행해 얻은 모든 결과 — 빨라짐, 오히려 느려짐, 화질 깨짐, OOM 포함 | `raw/`에 기록 → Python 스크립트(`optrec build`)가 `report.md`와 `models/`(챔피언 교체·한계·비추천 조합)에 자동 반영 |
| **이슈 (`issues/<exp_id>/`)** | 계획대로 실행이 안 되게 막는 예상 밖의 사고 — 구현 실수, 커널 빌드 실패, 의존성·환경 충돌, 로더 버그 등 | 보조 에이전트 1명(`issue-worker`)에게 위임해 `issues/<exp_id>/` 안에서 디버깅·수정·이슈 기록(`resolved` / `workaround` / `blocked`) 후 정상 실험으로 복귀 |

## Operating Rules

1. **Start Clean**: Run `uv run optrec start <exp_id> --model <key> --gpu <gpu> --bench <id> --kind <baseline|challenger>` to create `experiments/<exp_id>/` and `issues/<exp_id>/` together.
2. **Keep `experiments/<exp_id>/` Pure**: Only files matching `spec.json`'s `expected_files` belong in `experiments/<exp_id>/`. Do not put debugging scripts or scratch logs inside `experiments/<exp_id>/`.
3. **Structured Data Only (Data & Hub Areas)**:
   - Schema definitions live in `src/optimization_record/schema.py`.
   - Record data strictly in JSON files: `techniques/L*.json`, `benchmarks/*/benchmark.json`, `experiments/*/spec.json`, `experiments/*/raw/*/run.json`, `issues/*/issue.json`.
   - Never manually edit auto-generated Markdown outputs (`experiments/*/report.md`, `issues/*/issue.md`, `models/*/summary.md`, `models/index.md`, `models/*/state.json`, `models/catalog.json`). Always regenerate them via `uv run optrec build`.
4. **Mandatory Delegation to `issue-worker`**:
   - Delegate immediately to `.agents/agents/issue-worker.md` whenever `uv run optrec check` reports `[UNPLANNED_FILES]` or an unexpected execution accident blocks a planned run twice.
   - Move any unplanned files into `issues/<exp_id>/debug/` and let `issue-worker` debug, fix or document a workaround, write `issues/<exp_id>/issue.json`, and return a one-line status so the main flow can resume.
5. **Pre-Commit Gate**: Run `uv run optrec check` and `uv run optrec build` (plus `uv run pytest` when `src/` or `tests/` changed) before committing.
