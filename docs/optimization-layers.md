# 병목 진단 렌즈 (`D1~D6`) · 아키텍처 내부 (`L1~L7`) · 정적 파일 경계 (`weights`)

![ComfyUI 코어 기능을 여섯 진단 깊이에 연결한 예시](optimization-layers.svg)

> 이 문서는 특정 모델이나 도구 목록을 고정하는 문서가 아니라, **어떤 모델·GPU·런타임이든 병목을 쪼개 진단하기 위한 공통 기준(`D1~D6`)** 을 정의합니다.
> - 개별 기법 풀: [techniques/catalog.json](../techniques/catalog.json) (기법별 작용 깊이 `depths: [...]` 복수 표기)
> - 벤치마크 템플릿: `bench_templates/` (`common/` `D1~D4` 공통 골격 + `<modality>/` 모달리티 특화, `D1~D6` 전 깊이) · 정량 지표·계측 구조: [metrics-and-anatomy.md](metrics-and-anatomy.md) · 실측 허브: [models/index.md](../models/index.md)
> - 실행 환경 가이드: `runtimes/` ([ComfyUI](../runtimes/comfyui/overview.md), [vLLM](../runtimes/vllm/overview.md) 등 — 모델 횡단 관리)

## 1. 세 가지 경계

- **`D1~D6` (병목 진단 렌즈 — 동작·로직)**: 기술의 고정 서랍이 아니라, 런타임 동작과 병목을 OSI처럼 수직으로 쪼개 보는 분석 프레임워크다. 하나의 기법이나 런타임 모듈은 여러 `D` 깊이에 동시에 걸칠 수 있다.
- **`L1~L7` (아키텍처 내부 레벨 — `D3` 전용)**: 모델 내부를 연산(`L1`)부터 모델 전체(`L7`)까지 나누는 분류로, `D3 Architecture` 안에서만 사용한다.
- **`weights` (정적 파일 경계 — `D` 바깥의 독립 축)**: 이미 만들어진 모델 텐서 파일 자체(`checkpoint`, `quant`, `format`)를 기록한다. `D1~D6`은 그 파일을 실행하는 동작·로직을 다룬다.

## 2. `D1~D6` 진단 깊이 기준

| 깊이 | 이름 | 핵심 진단 질문 | 다루는 범위 (대표 예시일 뿐 한정되지 않음) |
| --- | --- | --- | --- |
| **`D1`** | **Hardware** | 이 물리 GPU·호스트가 무엇을 지원하고 얼마나 담는가? | GPU 아키텍처·SM 세대, 하드웨어 연산 유닛 지원, 물리 VRAM·시스템 RAM 용량, 대역폭·전송 한계 |
| **`D2`** | **Execution** | 같은 연산과 데이터 이동을 어떤 소프트웨어 방식으로 실행하는가? | 커널 구현(CUDA·Triton 등), 라이브러리·빌드 선택, 컴파일·그래프, 메모리 상주·오프로드 정책 |
| **`D3`** | **Architecture** | 모델 내부의 어느 부위를 대상으로 바꾸거나 우회하는가? | 아래 `L1~L7` 부위별 적용 대상, 모듈별 정밀도 분리, 어댑터(LoRA 등) 부착·우회 |
| **`D4`** | **Inference / Training** | 모델의 추론 또는 학습 과정을 어떻게 줄이거나 바꾸는가? | 추론(생성·샘플링·스텝/토큰 절감·KV 정책 등) 및 학습(구현예정) |
| **`D5`** | **Pipeline** | 단일 기본 태스크를 이루는 모델 세트 전체에서 어디가 병목인가? | 기본 태스크 1개의 최소 완결 단위(예: `TE → DiT → VAE`). **표준 `baseline` 측정 기준.** |
| **`D6`** | **Workflow** | 여러 작업이 얽힌 실전 구성에서 중복·전환 비용을 어떻게 줄이는가? | 복합 그래프·다단계 후처리·LLM 복합 태스크 프리셋. **실전 Top-down 진단 출발점.** |

- **`D1` vs `D2` 경계**: 물리 GPU·인스턴스를 바꾸지 않으면 안 변하는 제약은 **`D1`**, 같은 GPU 위에서 커널·빌드·컴파일·메모리 이동 옵션으로 바꾸는 것은 **`D2`** 다.
- **실전 진단 흐름 (Top-down)**: 실전에서는 보통 **`D6`에서 시작**해 구역을 나누고 중복 연산·불필요한 모델 전환을 먼저 걷어낸 뒤, 병목이 걸린 구역만 필요에 따라 깊이(`D5 → D1`)와 넓이를 조절하며 파고든다.
- **실행 환경(`runtimes/`) 해석**: ComfyUI·vLLM 같은 실행 환경은 기법 풀과 분리해 `runtimes/<runtime>/overview.md`에 두되, 위 그림의 ComfyUI·vLLM 예시처럼 내부 모듈을 `D1~D6` 관점으로 쪼개어 병목·커스텀 포인트를 관리한다.

## 3. `D3` Architecture 내부 레벨 (`L1~L7`)

`D3` 안에서 "모델의 어느 부위에 적용했는가"를 좁혀 볼 때만 `L1~L7`을 사용한다.

| 레벨 | 이름 | 의미 (예시) |
| --- | --- | --- |
| `L1` | Operator | 개별 기본 연산 (행렬곱, Softmax, 정규화 등) |
| `L2` | Layer | 단일 레이어 (Linear, Conv, Embedding, Norm 등) |
| `L3` | Submodule | 기능 단위 모듈 (Attention, Dense/MoE FFN, 잔차 경로 등) |
| `L4` | Block | 반복되는 단일 블록 (Transformer/DiT/VAE Block 등) |
| `L5` | Block Stack | 연속 블록 구간·반복 코어·전/후반부 스택 |
| `L6` | Component | 복합 모델의 구성요소 (Text/Vision Encoder, Backbone, VAE 등) |
| `L7` | Model | 독립 체크포인트 전체 구조 및 변형 (Base/SFT, 증류·병합판 등) |

## 4. `D4` Inference / Training 예시

> **추론 vs 학습 경계 (LoRA·증류 등 양쪽에 걸치는 항목 기준)**
> - **추론 (`Inference`)**: 이미 만들어진 가중치·어댑터를 **가져다 조절·적용해 추론 비용을 줄이는 관점** (예: `distilled weights` 기반 `few-step sampling`/`guidance-free`, `LoRA SVD` 압축)
> - **학습 (`Training`, 구현예정)**: 가중치·어댑터를 **직접 학습할 때의 비용·메모리·품질을 최적화하는 관점** (예: `DMD`·`guidance distillation` 학습, `LoRA` 학습)

### 추론 (`Inference`)

#### AR

| 단계 | 최적화 기법 예시 |
| --- | --- |
| Prefill | prefix caching, context cache |
| Decode | KV cache quantization, speculative decoding (MTP 등) |

#### Diffusion / Flow Matching

| 단계 | 최적화 기법 예시 |
| --- | --- |
| Guidance | uncond pass skip (scheduled CFG 등), distilled weights 기반 guidance-free |
| Sampling | step caching/extrapolation (EasyCache · Spectrum), resolution switching (SPEED), distilled weights 기반 few-step sampling, LoRA SVD 압축 |

### 학습 (`Training`, 구현예정)

| 범위 | 최적화 기법 예시 |
| --- | --- |
| 공통 (Forward / Memory) | gradient checkpointing, mixed precision |
| 공통 (Parameter / Update) | PEFT (LoRA 등), low-bit optimizer, distillation 계열 (knowledge·step·guidance distillation 등) |
| 패러다임 특화 | sequence packing (AR), timestep sampling (Diffusion / Flow Matching) 등 |

## 5. `weights` 정적 파일 경계 (`run.json`)

실행 전에 이미 디스크에 존재하는 가중치 파일 정보는 `D1~D6`과 섞지 않고 `run.json`의 `weights` 블록 3개 필드로 기록한다.

- `checkpoint`: 로드한 모델 체크포인트/파일 식별자
- `quant`: 가중치 양자화·정밀도 방식 (예: `bf16`, `fp8`, `int8_convrot`, `nvfp4`, `gguf_*` 등 — 실측 시 자유롭게 확장)
- `format`: 파일·컨테이너 포맷 (예: `safetensors`, `gguf` 등)

같은 `weights` 파일이라도 `D1`(SM 지원)·`D2`(실행 커널)·`D3`(부위별 우회)·`D4`(KV/샘플링)에 따라 성능과 품질이 달라지므로, 두 축을 분리해 기록한다.
