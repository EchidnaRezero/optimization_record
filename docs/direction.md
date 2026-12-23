# Project Direction — optimization_record

## 1. 목적

SLM, VLM, VLA, DiT를 우선 대상으로 하며 향후 어떤 복잡하고 무거운 아키텍처가 도입되더라도 **추론(우선) · 학습(확장) 환경의 GPU/사양별 최적화 조합을 일관되게 실측·기록하고, 다른 프로젝트가 시행착오 없이 바로 가져다 쓸 실행 레시피와 기법 채택 근거를 축적**하는 프로젝트다.

- **핵심 관점 (AI 프로젝트 방향성 가이드 기준)**:
  - **관점 4 (추론 최적화)**: 병목 계측, 양자화·어텐션·캐싱·오프로드·엔진 옵션 조합의 속도-VRAM-품질 트레이드오프와 조합 충돌 규명
  - **관점 1·2 확장 (적용 조건 탐색 & 학습 확장)**: 기법이 언제 통하고 언제 깨지는지 경계 확인, 추후 학습(`mode="train"`) 프로파일링·최적화까지 동일 스키마로 수용

## 2. 핵심 설계 원칙

1. **단발 실전 검증과 심층 비교 분석을 모두 1급으로 지원**
   - Baseline 비교나 구간 분해가 없어도 단발 실행 성공 기록(`verified_run`)을 부담 없이 남긴다.
   - 미실측 커뮤니티 조합(`unverified_ref`)과 실제 계측 완료 기록(`verified_run`, `analyzed`)을 엄격히 분리한다.
2. **실행 환경과 계측의 분리 (2-레이어 계측)**
   - 순수 PyTorch뿐 아니라 `vLLM`, `SGLang`, `llama.cpp`, `Strata`, `ComfyUI` 및 커스텀 엔진/커널/노드까지 외부 `HardwareProbe`(VRAM·RAM·시간) + 백엔드 고유 지표로 동일한 `RunRecord`에 담는다.
3. **3단 드릴다운 문서·실험 계층**
   - **1층 (`models/<model>/`, `techniques/`)**: 타 프로젝트가 바로 채택하는 압축 요약(`overview.md`), 실행 파일(`recipes/`), 구동 지식(`model_info.md`), 트러블슈팅(`issues.md`), 기법 분석 카드
   - **2층 (`experiments/<exp_id>/report.html`, `review.md`, `notes.md`)**: `raw/`에서 자동 생성되는 `design_template` 기반 단일 파일 HTML 리포트
   - **3층 (`experiments/<exp_id>/raw/`)**: `run_record.json`, 실행 설정 스냅샷, `breakdown.json`, 비교 산출물(`artifacts/`) — 단일 원본(Single Source of Truth)
4. **Plan Gate 기반 자동화**
   - GPU 비용이 드는 실행 전에는 `design.md`(후보 순서·종료 규칙·산출물)를 오프라인 작성해 1회 승인받고, 승인된 범위 안에서 자동 순환 루프를 수행한다.
