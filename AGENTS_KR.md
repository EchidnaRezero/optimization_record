# 에이전트 지침 — optimization_record

## 환경 (비서비스 Git 프로젝트)

- **개발 및 오프라인 테스트**: `uv`를 사용하는 로컬 Windows PC (CPU).
- **런타임 및 GPU 측정**: 원격 GPU 환경(Colab CLI, 클라우드 SSH GPU 서버) 또는 명시적으로 요청된 로컬 GPU.

## 진단 축 및 4대 축 거버넌스

- `D1~D6`(병목 진단 렌즈), `L1~L7`(`D3` 내부 전용), `weights`(`checkpoint`, `quant`, `format` 정적 파일 경계)의 단일 기준 문서(single source of truth)로 [docs/optimization-layers.md](docs/optimization-layers.md)를 따릅니다.
- 4대 관리 축에 대해서는 [docs/direction.md](docs/direction.md)를 따릅니다:
  - `bench_templates/` (`common/` + `<modality>/`, `D1~D6` 템플릿, 스크립트 및 평가 항목 목록)
  - `techniques/catalog.json` (다단계 깊이 `depths: [...]`를 갖춘 개별 최적화 단위)
  - `runtimes/<runtime>/` (모델 횡단 런타임 가이드: `D1~D6` 맵, 함정(pitfalls), 커스텀 지점이 포함된 `overview.md`)
  - `models/` (`(model × GPU × benchmark)` 단위로 자동 생성되는 허브)

## 실험 vs 이슈 경계

| 구분 | 상황 | 처리 방식 |
| --- | --- | --- |
| **실험 (`experiments/<exp_id>/`)** | 계획된 실행의 모든 결과 — 속도 향상, 속도 저하, 품질 저하 또는 OOM | `raw/` 아래에 기록 -> `optrec build`가 `report.md`와 `models/`(챔피언 승격, 한계치(envelope), 양자화별(by-quant), 비추천(avoid))를 자동으로 업데이트 |
| **이슈 (`issues/<exp_id>/`)** | 계획된 실행을 가로막는 예상치 못한 실행 장애 — 코드 버그, 커널 빌드 실패, 의존성/환경 충돌, 로더 버그 | `issue-worker`에 위임해 디버깅하고 수정 또는 우회 방법을 문서화한 뒤 `issues/<exp_id>/issue.json`을 작성하고 실험을 재개(여러 모델에 걸친 런타임 근본 원인은 `runtimes/<runtime>/overview.md`로 승격) |

## 운영 규칙

1. **깨끗하게 시작**: `uv run optrec start <exp_id> --model <key> --gpu <gpu> --bench <id> --kind <baseline|challenger>`(선택 사항으로 `--family` 포함)를 실행해 `experiments/<exp_id>/`와 `issues/<exp_id>/`를 함께 생성합니다.
2. **`experiments/<exp_id>/` 순수성 유지**: `experiments/<exp_id>/`에는 `spec.json`의 `expected_files`와 일치하는 파일만 둡니다. 디버깅 스크립트나 임시 로그는 `experiments/<exp_id>/` 안에 두지 않습니다.
3. **구조화된 데이터만 사용 (데이터 및 허브 영역)**:
   - 스키마 정의는 `src/optimization_record/schema.py`에 있습니다.
   - 데이터는 JSON 파일에만 기록합니다: `techniques/catalog.json`, `bench_templates/**/benchmark.json`, `experiments/*/spec.json`, `experiments/*/raw/*/run.json`, `issues/*/issue.json`.
   - 자동 생성되는 Markdown 출력물(`experiments/*/report.md`, `issues/*/issue.md`, `models/*/summary.md`, `models/index.md`, `models/*/state.json`, `models/catalog.json`, `techniques/index.md`, `runtimes/index.md`, `bench_templates/index.md`)을 수동으로 편집하지 않습니다. 항상 `uv run optrec build`로 재생성합니다.
4. **`issue-worker` 필수 위임**:
   - `uv run optrec check`가 `[UNPLANNED_FILES]`를 보고하거나 예상 밖의 실행 사고로 계획된 실행이 두 번 막히면 즉시 `.agents/agents/issue-worker.md`에 위임합니다.
   - 계획 외 파일을 `issues/<exp_id>/debug/`로 옮기고, `issue-worker`가 디버깅, 수정 또는 우회 방법 문서화, `issues/<exp_id>/issue.json` 작성 후 한 줄 상태를 반환해 메인 흐름이 재개되도록 합니다.
5. **커밋 전 게이트**: 커밋 전 `uv run optrec check`와 `uv run optrec build`를 실행합니다(`src/` 또는 `tests/`가 변경된 경우 `uv run pytest` 포함).
