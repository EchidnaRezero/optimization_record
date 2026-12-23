# optimization_record

SLM, VLM, VLA, DiT 및 향후 신규 대형 아키텍처의 **추론(우선) · 학습(확장) 최적화 옵션 실측 기록, 바로 채택 가능한 모델별 실행 레시피, 가속기법 메커니즘 분석**을 관리하는 저장소입니다.

## 모델 × GPU 현황

| 모델 | 아키텍처 | 검증 현황 | 바로가기 |
| --- | --- | --- | --- |
| `qwen35_9b` | SLM | `unverified_ref` (이관 완료, 실측 대기) | [overview.md](models/qwen35_9b/overview.md) · [model_info.md](models/qwen35_9b/model_info.md) |
| `qwen4_35b_a3b` | SLM (MoE) | `unverified_ref` (이관 완료, 실측 대기) | [overview.md](models/qwen4_35b_a3b/overview.md) · [model_info.md](models/qwen4_35b_a3b/model_info.md) |

## 폴더 및 문서 지도

| 경로 | 역할 |
| --- | --- |
| `models/<model>/` | **1층 (바로 채택)** — `overview.md`(GPU별 최적 조합표), `recipes/`(실행 파일), `model_info.md`(구동 지식), `issues.md`(트러블슈팅) |
| `techniques/` | **1층 (기법 분석)** — 가속기법 내부 원리·조건별 민감도·조합 충돌·품질 근거 카드 |
| `experiments/<exp_id>/` | **2층 (시각 리포트) + 3층 (원본)** — `design.md`(설계·종료 규칙), `report.html`(`design_template` 자동 빌드), `review.md`(시니어 판정), `raw/`(`run_record.json`·스냅샷·`artifacts/`) |
| `reviews/` | 실험 전 설계 제안 및 프로젝트 단위 시니어 리뷰 기록 |
| `src/optimization_record/` | 무-GPU 코어 패키지 (스키마, 외부 `HardwareProbe`, 백엔드 Plan 빌더, SQLite 스토어, `design_template` 리포트 빌더, CLI) |
| `tests/` | 로컬 CPU 오프라인 단위·계약 테스트 (`uv run pytest`) |
| `docs/` | [direction.md](docs/direction.md), [architecture.md](docs/architecture.md), `reference/engines/` |
| `plan/` | [status.md](plan/status.md) 및 마일스톤 진행 현황 |

## 빠른 실행 (로컬 CPU)

```cmd
uv sync --group dev
uv run pytest
uv run optrec sync --runs-root experiments --db local/runs.sqlite
uv run optrec report experiments/<exp_id>
```
