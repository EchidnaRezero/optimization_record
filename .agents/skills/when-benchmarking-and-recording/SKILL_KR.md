---
name: when-benchmarking-and-recording
description: "When a user or orchestrator needs to build offline execution plans, run approved inference or training benchmarks on local or remote GPUs (vLLM, llama.cpp, ComfyUI, PyTorch, custom engines), and capture raw RunRecord JSON, config snapshots, breakdowns, and quality artifacts, follow this procedure. Do not use for writing final summary docs or HTML reports (use when-publishing-recipes-and-reports) or pure model/technique literature research (use when-onboarding-model-or-technique)."
---

# 벤치마킹 및 기록 시 (When Benchmarking and Recording)

`optrec`로 실험 추적을 스캐폴딩하고, 실행 전 보안 및 Plan-Gate 검사를 강제하며, `HardwareProbe` 하에서 실행하여 검증된 `raw/` 레코드를 캡처한다.

## 1. 실험 스캐폴딩 및 게이트 통과 (오프라인)

```cmd
uv run optrec init-exp <exp_id> --model-id <model_id> --gpu <gpu> --mode <inference|train> --max-rounds <N>
uv run optrec audit --hf <owner/repo> [--revision <sha>]
```

- GPU 런타임을 프로비저닝하기 전에 `experiments/<exp_id>/design.md`(또는 단일 검증 실행에 대한 명시적 사용자 승인)에 대한 사용자 승인을 받는다.
- 원격 실행 전에 로컬 CPU 오프라인 plan/단위 테스트(`uv run pytest`)를 실행한다.

## 2. 실행 및 `experiments/<exp_id>/raw/<run_id>/` 캡처

1. 설정 스냅샷(`plan.json` 또는 `workflow.json`)과 고정된 출처(엔진 버전, 저장소 URL, 커밋 SHA)를 저장한다.
2. 외부 `HardwareProbe`(`src/optimization_record/probes.py`) 하에서 실행하고 백엔드 고유 지표(`http_server`, `comfyui`, `cli_runner`, 또는 `inprocess_python`)를 수집한다.
3. `run_record.json`(`status`: `ok`/`oom`/`error`, `record_level`: `verified_run`/`analyzed`)과 요청된 `breakdown.json` 및 `label`별로 매칭된 상대 `artifacts/`를 저장한다. 실패한 실행을 버리거나 지표를 날조하지 않는다.
   - `docs/metrics_guideline.md`의 3축 구조를 따른다:
     1. **정량적 지표(Quantitative Metrics)**: `execution_scope`(`standalone` 또는 `pipeline`)를 설정하고 파이프라인이나 엔진 오버헤드(`platform_overhead_ms` 파생)를 분해할 때는 `stages`를 기록하며, 표준 키를 사용하고 커스텀 키는 `design.md`에 문서화한다.
     2. **정성적 아티팩트(Qualitative Artifacts)**: 정량화할 수 없는 품질 출력은 억지로 숫자 점수를 매기지 않고 `label`별로 매칭된 raw `artifacts/` 샘플(`image`, `audio`, `heatmap`, `text`, `video`, `plot`, `data`)로 저장한다.
     3. **작업 레퍼런스 / 정상 범위(Task Reference / Sanity Band)**: 관련 있는 경우 `metrics`에 작업 이름/결과 맥락을 기록해 `senior-reviewer`가 `design.md`의 정상 범위(지연 시간, 출력/토큰 볼륨, 품질 하한선)와 대조해 출력을 확인할 수 있도록 한다.
4. `experiments/<exp_id>/loop_state.json`을 업데이트한다. 일시적 재시도 1회 후 2–3회 반복 실패하면 `senior-reviewer`에 에스컬레이션한다.

## 3. 출력 검증

```cmd
uv run optrec validate experiments/<exp_id>
```
