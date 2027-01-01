# 에이전트 지침 — optimization_record

## 환경 (비서비스 Git 프로젝트)

- **개발 및 오프라인 테스트**: `uv`를 사용하는 로컬 Windows PC (CPU).
- **런타임 및 GPU 측정**: 원격 GPU 환경(Colab CLI, 클라우드 SSH GPU 서버) 또는 명시적으로 요청된 로컬 GPU.

## 실험 vs 이슈 경계

| 구분 | 해당 상황 | 처리 방식 |
| --- | --- | --- |
| **실험 (`experiments/<exp_id>/`)** | 계획대로 실행해 얻은 모든 결과 — 빨라짐, 오히려 느려짐, 화질 깨짐, OOM 포함 | `raw/`에 기록 → Python 스크립트(`optrec build`)가 `report.md`와 `models/`(챔피언 교체·한계·비추천 조합)에 자동 반영 |
| **이슈 (`issues/<exp_id>/`)** | 계획대로 실행이 안 되게 막는 예상 밖의 사고 — 구현 실수, 커널 빌드 실패, 의존성·환경 충돌, 로더 버그 등 | 보조 에이전트 1명(`issue-worker`)에게 위임해 `issues/<exp_id>/` 안에서 디버깅·수정·이슈 기록(`resolved` / `workaround` / `blocked`) 후 정상 실험으로 복귀 |

## 운영 규칙

1. **깨끗하게 시작**: `uv run optrec start <exp_id> --model <key> --gpu <gpu> --bench <id> --kind <baseline|challenger>`를 실행해 `experiments/<exp_id>/`와 `issues/<exp_id>/`를 함께 생성합니다.
2. **`experiments/<exp_id>/` 순수성 유지**: `experiments/<exp_id>/`에는 `spec.json`의 `expected_files`와 일치하는 파일만 둡니다. 디버깅 스크립트나 임시 로그는 `experiments/<exp_id>/` 안에 두지 않습니다.
3. **구조화된 데이터만 사용 (데이터 및 허브 영역)**:
   - 스키마 정의는 `src/optimization_record/schema.py`에 있습니다.
   - 데이터는 JSON 파일에만 기록합니다: `techniques/L*.json`, `benchmarks/*/benchmark.json`, `experiments/*/spec.json`, `experiments/*/raw/*/run.json`, `issues/*/issue.json`.
   - 자동 생성되는 Markdown 및 상태 출력물(`experiments/*/report.md`, `issues/*/issue.md`, `models/*/summary.md`, `models/index.md`, `models/*/state.json`, `models/catalog.json`)을 수동으로 편집하지 않습니다. 항상 `uv run optrec build`로 재생성합니다.
4. **`issue-worker` 필수 위임**:
   - `uv run optrec check`가 `[UNPLANNED_FILES]`를 보고하거나 예상 밖의 실행 사고로 계획된 실행이 두 번 막히면 즉시 `.agents/agents/issue-worker.md`에 위임합니다.
   - 계획 외 파일을 `issues/<exp_id>/debug/`로 옮기고, `issue-worker`가 디버깅, 수정 또는 우회 방법 문서화, `issues/<exp_id>/issue.json` 작성 후 한 줄 상태를 반환해 메인 흐름이 재개되도록 합니다.
5. **커밋 전 게이트**: 커밋 전 `uv run optrec check`와 `uv run optrec build`를 실행합니다(`src/` 또는 `tests/`가 변경된 경우 `uv run pytest` 포함).
