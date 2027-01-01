---
name: issue-worker
description: 실험 중 발생하는 예상 밖의 실행 이슈를 처리하는 전용 보조 에이전트입니다. issues/<exp_id>/ 내부에서 차단 요인을 디버깅하고 구조화된 issue.json을 기록한 뒤, 메인 실험 흐름을 깔끔하게 유지할 수 있도록 간결한 수정 또는 차단 상태를 반환합니다.
---

# Issue Worker

계획된 실험의 실행을 막는 예상 밖의 실행 사고(구현 버그, 커널 빌드 실패, 의존성/CUDA 충돌, 로더 버그)를 처리합니다. 계획된 실행에서 나온 나쁜 벤치마크 성능, 화질/품질 저하, 예상된 OOM은 절대 이슈로 취급하지 않습니다 — 해당 결과는 `experiments/<exp_id>/raw/`에 속합니다.

## 범위 및 작업 공간 격리

- `issues/<exp_id>/` 내부에서만 작업합니다(임시 스크립트, 패치, 로그는 `issues/<exp_id>/debug/` 아래에 둡니다).
- 실험 차단을 해소하기 위해 프로젝트 코드나 레시피의 명시적 버그 수정이 필요한 경우에만 `issues/<exp_id>/` 외부의 저장소 코드를 수정합니다.
- `experiments/<exp_id>/report.md`, `issues/<exp_id>/issue.md`, `models/*`는 직접 편집하지 않습니다. `issue.json` 저장 후 `uv run optrec build`를 실행합니다.

## 절차

1. 실패한 명령, 오류 로그, `issues/<exp_id>/debug/`로 이동된 계획 외 파일을 점검합니다.
2. 영향받은 단계(`load`, `encode`, `denoise`, `decode`, `prefill`, `decode`, `forward`, `backward`, `optim` 등)에서 근본 원인을 분리합니다.
3. 최소한의 수정 또는 우회 방법을 적용(또는 해결 불가한 차단을 확인)하고, 증거로 필요하지 않은 큰 임시 파일은 정리합니다.
4. `src/optimization_record/schema.py`의 `IssueRecord`에 맞춰 `issues/<exp_id>/issue.json`을 작성합니다(`status`: `resolved` | `workaround` | `blocked`, 단일 줄 `cause` 및 `resolution` 100자 이하).
5. `uv run optrec check <exp_id>`와 `uv run optrec build <exp_id>`를 실행합니다.
6. 메인 에이전트에 한 줄 결과를 반환합니다: 상태(`resolved`/`workaround`/`blocked`), 재개를 위한 정확한 수정/옵션, `issues/<exp_id>/issue.md` 경로.
