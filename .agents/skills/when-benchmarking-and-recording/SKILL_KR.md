---
name: when-benchmarking-and-recording
description: "When a user or orchestrator needs to build offline execution plans, run approved inference or training benchmarks on local or remote GPUs (vLLM, llama.cpp, ComfyUI, PyTorch, custom engines), and capture raw RunRecord JSON, config snapshots, breakdowns, and quality artifacts, follow this procedure. Do not use for writing final summary docs or HTML reports (use when-publishing-recipes-and-reports) or pure model/technique literature research (use when-onboarding-model-or-technique)."
---

# 벤치마킹 및 기록 시 (When Benchmarking and Recording)

어떤 엔진이나 플랫폼에서든 승인된 최적화 조합을 재현 가능하게 실행하고 `experiments/<exp_id>/raw/<run_id>/` 아래에 완전하고 검증 가능한 raw 근거 데이터를 캡처한다.

## 1. 사전 조건 및 Plan Gate 확인

1. `experiments/<exp_id>/design.md`가 존재하고 사용자 승인을 받았는지(또는 단일 `verified_run`에 대한 명시적 사용자 승인이 있는지) 확인한다.
2. 대상 환경 제약을 확인한다:
   - **로컬 CPU (`code-builder`)**: GPU 없이 오프라인 plan, 스키마, 레시피 템플릿을 빌드/검증하고 `pytest`를 실행한다.
   - **원격/로컬 GPU (`gpu-runner`)**: 가중치 다운로드나 서버 시작 전에 사용 가능한 GPU 모델, VRAM, 디스크 공간, 세션 연결 상태를 확인한다.
   - 명시적 사용자 승인 없이 로컬 PC에 >= 2 GB 파일 다운로드 또는 >= 1 GB 패키지 설치를 절대 수행하지 않는다.

## 2. 실행 계획 및 출처 조립

워크로드를 실행하기 전에 `experiments/<exp_id>/raw/<run_id>/` 안에 정확한 설정 스냅샷을 동결하고 저장한다:
- **백엔드 유형**: `http_server`(vLLM, SGLang, llama-server), `comfyui`, `cli_runner`(llama-bench, Strata, 커스텀 바이너리, `torchrun` 학습), 또는 `inprocess_python`.
- **설정 스냅샷**: 정확한 `argv` + `env`(`plan.json`) 또는 정확한 ComfyUI 워크플로우 JSON(`workflow.json`).
- **출처(Provenance)**: 엔진 버전, 커스텀 엔진/커널/ComfyUI 커스텀 노드의 git 저장소 URL + 커밋 SHA + dirty 상태, CUDA/Torch/Triton 버전.
- **최적화 조합**: 다중 기법 스택을 한 단위로 기록할 수 있도록 적용된 모든 기법(`category`, `name`, `implementation`, `params`)을 나열한다.

## 3. 외부 하드웨어 프로브 하에서 실행

1. 백엔드에 관계없이 Peak VRAM, VRAM 타임라인, GPU 사용률, Host RAM, cold start 시간, wall time이 동일하게 측정되도록 워크로드를 외부 `HardwareProbe`(NVML / `nvidia-smi` 폴링 + `psutil`)로 감싼다.
2. 백엔드 고유 지표를 `metrics`에 수집한다:
   - `http_server` (SLM/VLM): TTFT, TPOT, tok/s, input/output/reasoning 토큰, `finish_reason`, 서버 `/metrics`.
   - `comfyui` (DiT): 노드별 타이밍, 스텝당 소요 시간, 총 스텝 수, 해상도/프레임.
   - `cli_runner` / `inprocess_python` (VLA / Train / Custom): Hz, action chunk latency, step time, samples/sec, MFU, loss/OOM 플래그.
3. `design.md`에서 요청된 경우 다음을 캡처한다:
   - `breakdown.json`: 노드별, 스텝별 또는 prefill/decode 타이밍 및 메모리 델타.
   - `artifacts/`: 실행 간 일치하는 `label` 키를 가진 출력 샘플(예: `kind: "image"`인 `prompt_01.webp`, `kind: "heatmap"`인 `layer_sim.png`, `kind: "text"`인 `out_01.txt`).

## 4. 검증된 `run_record.json` 및 체크포인트 저장

1. 다음을 포함해 `experiments/<exp_id>/raw/<run_id>/run_record.json`을 작성한다:
   - `status`: `ok`, `oom`, 또는 `error`
   - `record_level`: `verified_run`(단일 실행) 또는 `analyzed`(베이스라인/비교 실험의 일부)
   - `baseline_run_id`: 베이스라인 실행과 비교하는 경우 선택적 참조
   - `artifacts`: 상대 경로, `kind`, `label`, `group`
2. 실행이 실패(OOM, 크래시, 타임아웃)해도 `run_record.json`을 `status: "oom"` 또는 `"error"`로 작성하고 `stderr.log`를 저장한다 — 실패한 실행을 버리거나 지표를 만들어내지 않는다.
3. `experiments/<exp_id>/loop_state.json`(라운드 인덱스, 실행 경로, 상태, 현재까지 최고 실행)을 업데이트한다.
4. 2–3회 실패 에스컬레이션 규칙을 준수한다: 일시적 재시도 1회 후 같은 유형의 실패가 반복되면 오케스트레이터를 통해 `senior-reviewer` 진단에 에스컬레이션한다.

## 완료 기준

- `experiments/<exp_id>/raw/<run_id>/run_record.json`이 스키마 검증을 통과한다.
- 정확한 설정 스냅샷과 출처가 `run_record.json`과 함께 저장된다.
- 요청된 아티팩트가 실행 간 상대 경로와 일관된 `label` 값을 사용한다.
- `loop_state.json`이 완료되었거나 실패한 라운드를 정확히 반영한다.
