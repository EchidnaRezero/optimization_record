# 에이전트 지침 — optimization_record

## 환경 (비서비스 Git 프로젝트)

- **개발 및 오프라인 테스트**: 로컬 Windows PC (CPU), 프로젝트 로컬 환경에서 `uv`로 Python 관리. 로컬에서는 환경 독립적 검사(스키마, plan builder, store, report generator, 단위 테스트)만 실행한다.
- **런타임 및 GPU 측정**: 원격 GPU 환경(Colab CLI를 통한 Google Colab, SSH를 통한 클라우드 GPU 서버) 또는 명시적 승인이 있을 때만 로컬 GPU를 사용한다. 승인 없이 로컬에서 GPU 의존 워크로드를 실행하거나 수 GB급 모델을 다운로드하지 않는다.
- **프로바이더 바인딩**: 단일 프로바이더 Antigravity(`.harness/provider-lock.json`). `senior-reviewer`는 읽기 전용 Codex CLI(`gpt-6.3-astra`, high)를 primary로, `Gemini Carbon (High)`를 fallback/교차 검증으로 호출한다.

## Optimization Record 하네스

**목표** SLM, VLM, VLA, DiT 및 향후 아키텍처 전반에 걸쳐 재현 가능한 추론 및 학습 최적화 기록, 실행 가능한 모델 레시피, 기법 분석을 설계, 실행, 검증 및 발행한다.

**호출 조건** 새 모델이나 가속 기법 온보딩, 단일/자동화 루프 GPU 벤치마크 설계 및 실행, 실패하거나 성능이 저하된 최적화 실행 디버깅, 측정 또는 HTML 리포트 코드 작성, 레시피 및 실험 리포트 발행/업데이트 요청에는 `when-running-optimization-record` 스킬을 사용한다. 상태 질문에는 직접 답변하고 무관한 편집은 직접 처리한다.

**변경 이력**
| 날짜 | 변경 내용 | 대상 | 사유 |
| --- | --- | --- | --- |
| 2026-12-23 | 초기 하네스 구성 (5개 역할, 4개 스킬, Plan-Gate 자동 루프) | 전체 | 신규 `optimization_record` 프로젝트 설정 |
