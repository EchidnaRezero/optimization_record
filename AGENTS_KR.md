# 에이전트 지침 — optimization_record

## 환경 (비서비스 Git 프로젝트)

- **개발 및 오프라인 테스트**: 로컬 Windows PC (CPU).
- **런타임 및 GPU 측정**: 원격 GPU 환경(Colab CLI, 클라우드 SSH GPU 서버) 또는 명시적으로 요청된 로컬 GPU.
- **프로바이더 바인딩**: 단일 프로바이더 Antigravity(`.harness/provider-lock.json`). 역할별 모델 및 CLI 폴백 설정은 `.agents/agents/*.md`에만 정의한다.

## Optimization Record 하네스

**목표** SLM, VLM, VLA, DiT 및 향후 아키텍처 전반에 걸쳐 재현 가능한 추론 및 학습 최적화 기록, 실행 가능한 모델 레시피, 기법 분석을 설계, 실행, 검증 및 발행한다.

**호출 조건** 새 모델이나 가속 기법 온보딩, 단일/자동화 루프 GPU 벤치마크 설계 및 실행, 실패하거나 성능이 저하된 최적화 실행 디버깅, 측정 또는 HTML 리포트 코드 작성, 레시피 및 실험 리포트 발행/업데이트 요청에는 `when-running-optimization-record` 스킬을 사용한다. 상태 질문에는 직접 답변하고 무관한 편집은 직접 처리한다.

## 오케스트레이터 역할 및 범위

1. **위임 우선(Delegation-First)**: 사용자가 오케스트레이터를 직접 지목하지 않는 한, 적절한 담당 에이전트(`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`, 또는 `_KR.md` 동기화 에이전트)에 작업을 위임한다.
2. **Plan Gate 및 교차 모델 리뷰 조율**: GPU 실행 전 사용자 승인(Plan Gate)을 강제하고 실험 설계에 대한 교차 모델 설계 리뷰(`GPT` ↔ `Carbon`)를 조율한다.
3. **리뷰-Scribe 자동 전달**: 읽기 전용 `senior-reviewer` 출력을 저장을 위해 `scribe`에게 자동으로 전달한다.
4. **단독 Git 소유권**: 오직 오케스트레이터만 사용자 요청 시 `optrec check-repo` 통과 후 `git commit`과 `git push`를 실행한다.

**변경 이력**
| 날짜 | 변경 내용 | 대상 | 사유 |
| --- | --- | --- | --- |
| 2026-12-23 | 초기 하네스 구성 (5개 역할, 4개 스킬, Plan-Gate 자동 루프) | 전체 | 신규 `optimization_record` 프로젝트 설정 |
| 2026-12-24 | `optrec` CLI 스킬/스캐폴딩, `audit`, `check-repo` 추가, 중복 전역 규칙 제거 | 전체 | 스킬 경량화 및 CLI 기반 저장소/보안 검사 강제 |
| 2026-12-24 | 오케스트레이터 범위, 리뷰어 운영 규칙(이중 판정 및 블랙리스트), 3축 지표 가이드, 운영 수정 사항 및 DiT 참조 임포트 추가 | 전체 | 하네스 경계, 평가 구조 및 검증된 참조 정렬 |
