---
name: when-onboarding-model-or-technique
description: "When a user or orchestrator needs to document a new model architecture's loading constraints (model_info.md) or analyze an optimization technique, custom node, or engine fork (techniques/<tech>.md) before running GPU benchmarks, follow this procedure. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or publishing verified run reports (use when-publishing-recipes-and-reports)."
---

# 모델 또는 기법 온보딩 시 (When Onboarding Model or Technique)

보일러플레이트를 직접 손으로 작성하지 않고 `optrec` CLI 스캐폴딩을 사용하여 GPU 실행 전에 검증된 로딩 제약과 기법 동작 원리를 수집한다.

## 1. 기존 카탈로그 조회 및 사전 보안 감사

```cmd
uv run optrec query --target models --db local/runs.sqlite
uv run optrec audit --hf <owner/repo> [--revision <sha>]
```

- pickle 형식(`.pkl`/`.bin`)보다 `.safetensors` 또는 `.gguf`를 우선한다. 감사된 커밋 SHA(`revision`)를 기록한다.
- 공급망 또는 보안 위험이 발견되면 `uv run optrec add-issue <key> --category security ...`로 기록한다.

## 2. 모델 정보 스캐폴딩 및 작성 (`models/<key>/`)

```cmd
uv run optrec init-model <model_key> --model-id <canonical_id> --arch <slm|vlm|vla|dit|custom> --tags <t1,t2>
```

`models/<model_key>/model_info.md`에는 1차 출처 사실만 채운다(아키텍처 크기, 최대 컨텍스트/해상도, 필수 라이브러리 버전, `trust_remote_code`, 특수 오프로드 모듈, 파서, 외부 가중치 URL + 커밋 SHA). 테스트되지 않은 조합은 `unverified_ref`로 표시한다.

## 3. 기법 문서화 (`techniques/<tech_id>.md`)

메커니즘 카테고리(`quantization`, `attention_kernel`, `caching_or_skip`, `offload`, `compilation`, `parallelism`, `custom_kernel`, `other`), 내부 알고리즘/코드 경로, 저장소 + 커밋 SHA, 민감도 조건, 알려진 충돌을 문서화한다.

## 4. 인계

- `researcher`는 읽기 전용을 유지하고 구조화된 조사 결과를 반환한다. `scribe`가 `init-model`을 실행하고 문서를 작성한다.
- 온보딩 후 `models/index.md`가 자동 업데이트되도록 `uv run optrec sync`를 실행한다.
