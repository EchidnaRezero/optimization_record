---
name: when-onboarding-model-or-technique
description: "When a user or orchestrator needs to document a new model architecture's loading constraints (model_info.md) or analyze an optimization technique, custom node, or engine fork (techniques/<tech>.md) before running GPU benchmarks, follow this procedure. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or publishing verified run reports (use when-publishing-recipes-and-reports)."
---

# 모델 또는 기법 온보딩 시 (When Onboarding Model or Technique)

하위 프로젝트와 향후 벤치마크 실행에서 웹 검색을 반복하거나 숨겨진 로딩 요구 사항에 걸려 넘어지지 않도록 새 모델이나 가속 기법에 대한 신뢰할 수 있고 재사용 가능한 기술 사실을 수집한다.

## 1. 기존 기록 우선 확인

- 모델의 경우: `models/<model_id>/model_info.md`, `overview.md`, `issues.md`가 존재하면 먼저 확인한다.
- 기법의 경우: `techniques/<tech_id>.md`와 `docs/reference/`가 존재하면 먼저 확인한다.
- 검증된 사실을 중복 기록하지 않고, 누락된 제약, 버전 업데이트 또는 새 포크에 집중한다.

## 2. 모델 조사 (`model_info.md`)

1차 출처(모델 카드, `config.json`, modeling 코드, 공식 엔진 릴리스 노트)에서 다음을 수집하고 검증한다:
1. **식별 및 아키텍처**: 모델 ID, 아키텍처 계열(`slm`, `vlm`, `vla`, `dit`, `custom`), 전체 대 활성 파라미터(Dense/MoE), 컨텍스트/해상도 기본값.
2. **로딩 및 메모리 제약**: 최소 라이브러리 버전(`transformers`, `vllm`, `diffusers`, `torch` 등), `trust_remote_code` 필요 여부, CPU 오프로드 또는 특수 dtype이 필요한 특수 모듈(예: PLE/ngram 임베딩, 비전 인코더, VAE, 텍스트 인코더).
3. **엔진 및 파서 요구 사항**: 필수 reasoning/tool 파서, 특수 플래그, 알려진 비호환 플래그(예: prefix caching 충돌).
4. **보안 및 공급망 사전 점검**: pickle 형식(`.pkl`/`.bin`)보다 `.safetensors` 또는 `.gguf` 가중치를 우선한다. `uv run optrec audit --hf <owner/repo>`(또는 `uv run optrec audit <local_dir>`)를 실행해 `.py`(`--trust-remote-code`) 및 `tokenizer_config.json`(`chat_template`)을 확인하고, 검증된 커밋 SHA(`revision`)를 기록하며, 보고된 공급망 침해 사례는 `models/<model_id>/issues.md`용으로 표시한다.
5. **후보 커뮤니티 조합**: 현실적인 GPU 크기별 조합(예: L4 24GB, A100 40GB, H100 80GB)을 나열하고 측정 전까지 명시적으로 **`unverified_ref`**로 태그한다.

## 3. 기법 조사 (`techniques/<tech_id>.md`)

래퍼 이름(예: ComfyUI 커스텀 노드 이름) 너머의 기반 메커니즘을 문서화한다:
1. **메커니즘 카테고리**: 안정적인 축 중 하나를 할당한다(`quantization`, `attention_kernel`, `caching_or_skip`, `offload`, `compilation`, `parallelism`, `custom_kernel`, `other`).
2. **내부 동작**: 어떤 연산이나 메모리 전송을 줄이는지, forward/sampling/training 패스의 어느 지점에 개입하는지, 어떤 근사를 수행하는지.
3. **출처(Provenance)**: 정확한 저장소 URL, 커밋 SHA 또는 릴리스 태그, 주요 설정 가능한 파라미터.
4. **예상 트레이드오프 및 충돌**: 속도 향상이 커지거나 저하되는 조건(배치 크기, 해상도, 스텝 수, GPU 아키텍처), 품질 실패 모드, 다른 기법과의 알려진 충돌.

## 4. 작성을 위한 인계

- `researcher`는 읽기 전용을 유지하고 구조화된 결과를 오케스트레이터에 반환한다.
- `scribe`는 `models/<model_id>/model_info.md`(`recipes/`와 엄격히 분리) 또는 `techniques/<tech_id>.md`를 작성하며, 테스트되지 않은 모든 조합은 출처 링크 및 확인 날짜와 함께 `unverified_ref`로 명시한다.

## 완료 기준

- 모든 주장에 1차 출처 URL/커밋과 확인 날짜가 포함된다.
- 검증되지 않은 커뮤니티 조합이 검증된 측정치와 명확히 분리된다.
- 실제 GPU 실행이 필요한 미확인 항목이 `design.md`용으로 명시적으로 나열된다.
