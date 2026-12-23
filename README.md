# optimization_record

SLM, VLM, VLA, DiT 및 향후 신규 대형 아키텍처의 **추론(우선) · 학습(확장) 최적화 옵션 실측 기록, 바로 채택 가능한 모델별 실행 레시피, 가속기법 메커니즘 분석**을 관리하는 저장소입니다.

## 바로가기

- **전체 모델 최적화 카탈로그 (계열별 · GPU별 자동 생성 목차)**: [models/index.md](models/index.md)
- **설계 문서**: [direction.md](docs/direction.md) · [architecture.md](docs/architecture.md) · [metrics_guideline.md](docs/metrics_guideline.md) · [status.md](plan/status.md)
- **엔진 레퍼런스**: [vllm.md](docs/reference/engines/vllm.md) · [comfyui.md](docs/reference/engines/comfyui.md)

## 폴더 지도

| 경로 | 역할 |
| --- | --- |
| `models/` | **1층 (바로 채택)** — 자동 생성 목차(`index.md`) + 모델별 `meta.json`, `overview.md`, `recipes/`, `model_info.md`, `issues.md` |
| `techniques/` | **1층 (기법 분석)** — 가속기법 내부 원리·조건별 민감도·조합 충돌·품질 근거 카드 |
| `experiments/<exp_id>/` | **2층 (시각 리포트) + 3층 (원본)** — `design.md`, `report.html`(`design_template` 자동 빌드), `review.md`, `raw/`(`run_record.json`·스냅샷·`artifacts/`) |
| `reviews/` | 실험 전 설계 제안 및 프로젝트 단위 시니어 리뷰 기록 |
| `src/optimization_record/` | 무-GPU 코어 패키지 (스키마, `HardwareProbe`, 백엔드 Plan/Runner, 품질 검증기, SQLite 스토어, `design_template` 리포트 빌더, `optrec` CLI) |
| `tests/` | 로컬 CPU 오프라인 단위·계약 테스트 (`uv run pytest`) |

## 빠른 실행 (로컬 CPU)

```cmd
uv sync --group dev
uv run pytest
uv run optrec sync
uv run optrec query --target models
uv run optrec report experiments/<exp_id>
```
