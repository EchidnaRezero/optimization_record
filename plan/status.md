# Project Status

## 현재 단계

- **M0. 하네스 및 프로젝트 기반 구축** (진행 중)
  - [x] Git 초기화 및 Antigravity 프로바이더 락 바인딩 (`.harness/provider-lock.json`)
  - [x] 5역할 에이전트 및 4개 스킬 구축 + `_KR.md` 동기화
  - [x] 프로젝트 폴더 구조 및 `slm_optimize` 레퍼런스 이관
  - [x] 무-GPU 코어(`schema`, `specs`, `probes`, `backends`, `store`, `report`, `cli`) 구현 및 오프라인 테스트 통과

## 다음 마일스톤

- **M1. 첫 실측 파이프라인 검증**: Colab 또는 클라우드 GPU에서 첫 모델(SLM 또는 DiT) `verified_run` 1건 수집 → `report.html` 빌드 → `models/<model>/recipes/` 발행
- **M2. 백엔드 런너 확장**: `http_server`(vLLM 스트리밍/metrics), `comfyui`(WebSocket 노드별 타이밍), `cli_runner`(`llama.cpp`) 실측 런너 보강
