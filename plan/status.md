# Project Status

## 현재 단계

- **M0. 하네스 및 프로젝트 기반 구축** (완료)
  - [x] Git 초기화 및 Antigravity 프로바이더 락 바인딩 (`.harness/provider-lock.json`)
  - [x] 5역할 에이전트 및 5개 스킬 구축 + `_KR.md` 동기화
  - [x] 프로젝트 폴더 구조 및 `slm_optimize` 레퍼런스 이관
  - [x] 무-GPU 코어(`schema`, `specs`, `probes`, `backends`, `store`, `report`, `cli`, `runners`, `quality`, `audit`, `path_check`, `scaffold`, `env`) 구현 및 오프라인 테스트 통과
  - [x] 과거 이관 기준선 데이터(historical baseline records) 4개 실험 디렉터리·13건 `run_record.json` 적재 (신규 종단간 실측이 아닌 이관 자료; `design.md`/`review.md`/실측 워크플로우 정합성 정비 진행)

## 다음 마일스톤

- **M1. 신규 종단간 GPU 실측 파이프라인 검증 (Live End-to-End)**: Colab 또는 클라우드 GPU에서 `init-exp` → `design.md` 승인 → `audit` → `gpu-runner` 실측 → `senior-reviewer` 검증 → `report.html` 빌드 → `models/<model>/recipes/` 발행까지 전 과정을 신규 1건으로 완주 (과거 이관 기준선 기록과 구분)
- **M2. 백엔드 러너 및 리포트 확장**: `http_server`(vLLM 스트리밍/`ttft_ms`/`tpot_ms`), `comfyui`(WebSocket 노드별 타이밍 및 Audio/Video 수집), `cli_runner`(`llama.cpp`), `ai-showcase-detail` 리포트 빌더 보강
