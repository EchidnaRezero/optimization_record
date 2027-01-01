# Colab 추론 최적화 기술 풀 · 4계층 분류

![ComfyUI 코어 기능을 하드웨어부터 워크플로까지 여섯 계층에 연결한 예시](optimization-layers.svg)

**ComfyUI 코어로 보는 6개 계층** · 그림의 ①·②는 내부 실행 코드, ③·④는 사용자가 조작하는 기본 노드, ⑤·⑥은 노드를 연결한 범위다.

- **① Hardware → ② Execution** — [장치 관리 코드](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy/model_management.py#L1959)는 GPU의 FP8 연산 지원을 판별한다. [Attention 구현](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy/ldm/modules/attention.py#L577)에서는 PyTorch SDPA로 계산하는 경로를 볼 수 있다. 두 기능은 각각 독립된 예시다.
- **③ Architecture → ④ Inference** — [Load LoRA](https://github.com/Comfy-Org/ComfyUI/blob/master/nodes.py#L644)는 모델과 텍스트 인코더에서 가중치를 조정할 대상을 다룬다. [KSampler](https://github.com/Comfy-Org/ComfyUI/blob/master/nodes.py#L1453)는 샘플러·스케줄러·스텝 수로 생성 과정을 조절한다.

**⑤ Pipeline**은 여러 모델의 추론을 연결해 이미지나 영상 생성처럼 하나의 기능을 수행하는 단위다. 예를 들어 Text Encoder(TE)가 프롬프트를 벡터로 바꾸고, DiT 백본이 이 벡터를 조건으로 받아 잠재 표현을 생성하면, VAE Decoder가 이를 이미지나 영상으로 변환한다.

TE의 내부 구조를 분석할 때는 TE 자체를 하나의 모델(L7)로 볼 수 있다. 그래서 개별 모델의 구조는 ③ Architecture에서 다루고, TE → DiT → VAE Decoder처럼 모델 간에 어떤 데이터를 어떤 순서로 주고받는지는 ④ Inference 위에 둔 ⑤ Pipeline에서 다룬다.

[MiniMax H3 영상 워크플로](https://civitai.com/models/2831550)의 **RIFE VFI**도 ⑤ Pipeline에 해당한다. H3가 생성한 프레임 사이에 RIFE가 중간 프레임을 만들어 넣는다. 같은 재생 시간과 출력 프레임률에서 H3 생성 시간과 보간 시간을 합산해 비교한다.

기법의 **주 계층**은 옵션을 바꿨을 때 직접 달라지는 부분이다. 예를 들어 H3에서 Attention 커널을 바꾸면 ②, Attention을 계산할 영역을 줄이면 ③, 해당 블록을 실행할 스텝 수를 줄이면 ④다. 세 기법 모두 ③ L3 Attention에 영향을 준다.

[모델별 조사와 원본 링크](optimization-catalog.md) · [벤치마크 사례와 기록 항목](benchmark-catalog.md) · 조사 기준 2026-12-01~29, Fizgig `36c93b6f`, ninfer-all `1ee63e55e`. 표의 후보는 기존 구현·배포 기록 기준이며 Colab 실측 여부는 별도다.

## 독립 축 — 엔진별 기능과 담당 계층

한 행을 따라가면 한 엔진이 여러 계층에서 맡는 역할을 볼 수 있다. 같은 열을 세로로 읽으면 같은 계층을 다루는 구현을 비교할 수 있다. ①에는 하드웨어 선택 조건을, ②에는 그 조건에서 실행하는 연산과 데이터 이동을 적었다.

| 엔진·실행 도구 | ① Hardware · GPU 조건 | ② Execution · 실행 방식 | ③ Architecture · 적용 대상 | ④ Inference · 생성 전략 |
|---|---|---|---|---|
| [Fizgig](reference/Fizgig/docs/MINIMAX_H3.md) | 여유 VRAM으로 상주 블록 수 결정 | INT8 Linear·Attention, 블록 전송 | H3 DiT 블록·영상 VAE Decoder | Turbo 4·6단계, [Speed Boost](reference/Fizgig/src/fizgig/minimax/speed_boost.py) |
| [ninfer-all](reference/ninfer-all/docs/device-profiles.md) | GPU별 프로필 선택 | 연산 폭에 따른 커널·타일 선택 | [Inkling의 반복 Core와 MoE](reference/ninfer-all/docs/inkling2.md) | Inkling DSpark·Loop KV, [Qwen4 MTP·DFlash2](reference/ninfer-all/docs/qwen4-drafting.md) |
| [SGLang](optimization-catalog.md#minimax-h3) | H3의 RTX 4090 실측, Qwen4의 RTX PRO 6000 예제 | H3 FlashAttention·Sage/Sol 혼합 경로 | H3 DiT의 Attention, Qwen4 PLE 임베딩 표 | H3 Spectrum, [Qwen4 DFlash2](optimization-catalog.md#언어-모델의-추론-조합) |
| [Strata](optimization-catalog.md#언어-모델의-추론-조합) | Qwen4 CUDA 경로의 VRAM·호스트 RAM | 전문가 가중치 일부를 RAM에 배치 | Qwen4 MoE, Inkling 후반 블록 | Inkling Turbo·Turbo Max의 Tail Skip |
| [ComfyUI 및 확장 노드](optimization-catalog.md#양자화-파일과-실행-도구의-연결) | ComfyUI-FITQ 1.0은 SM80 이상, QuantFunc는 SM89·SM120 배포 확인 | comfy-kitchen 연산, FITQ 1.0 압축 해제·INT8 연산 | VEDA는 H3 Attention, QuantFunc는 모델별 TE·VAE | [Spectrum·SPEED 확장 노드](optimization-catalog.md#이미지와-영상에서-계산을-줄이는-방식) |

예를 들어 **H3의 Spectrum**은 ④의 스텝 예측 기법 하나로 관리하고, SGLang과 ComfyUI 노드를 각각 구현으로 연결한다. SGLang의 캐시 조합 제한과 ComfyUI 노드의 Turbo 병용 기록은 [각 구현에 따로 귀속한다](optimization-catalog.md#minimax-h3).

## ① Hardware — 실행 가능한 GPU와 메모리 조건

| Colab GPU | NVIDIA 아키텍처 | Colab SM | 같은 세대의 GeForce RTX 예시 | 후보를 가르는 조건 |
|---|---|---|---|---|
| L4 | Ada Lovelace | SM89 | 4090 · 4080 · 4070 Ti (SM89) | QuantFunc 배포 대상. H3 블록 전송량과 Drama 3 전문가 캐시가 남은 VRAM에 들어가는지 확인 |
| A100 40GB | Ampere | SM80 | 3090 · 3080 · 3060 (SM86) | ComfyUI-FITQ 1.0의 SM 조건 충족. 큰 모델은 가중치 상주 후 KV·활성값 여유 확인 |
| A100 80GB | Ampere | SM80 | 3090 · 3080 · 3060 (SM86) | 40GB와 같은 커널 조건에서 전체 상주로 전송이 사라지는지 구분 |
| G4에서 RTX PRO 6000 할당 시 | Blackwell | SM120 | 5090 · 5080 · 5070 Ti (SM120) | NVFP4·MXFP8 네이티브 경로 후보. 설치한 빌드와 실제 호출 커널 확인 |

**소비자용 RTX 실측을 읽을 때** 같은 SM이면 해당 커널을 우선 검토하되 속도와 메모리 사용량은 실측 GPU에 귀속한다. 특히 RTX 3090에서 쓴 SM86 전용 커널은 A100용 SM80 경로가 있는지 별도로 확인한다.

- **연산 지원** — GPU 이름·SM·지원 정밀도. [기존 배포판 조사](optimization-catalog.md#양자화-파일과-실행-도구의-연결)에서 QuantFunc의 SM80 지원은 미확인이다.
- **저장 용량** — 실제 여유 VRAM과 시스템 RAM. 같은 GPU도 세션에 따라 상주 가능한 범위가 달라진다.
- **전송 조건** — GPU 상주, RAM 전송, 디스크 접근을 구분한다. 전송을 유발하는 배치 정책은 ②에서 관리한다.

근거 · [NVIDIA GPU별 Compute Capability](https://developer.nvidia.com/cuda-gpus) · [NVIDIA 아키텍처별 대응표](https://docs.nvidia.com/datacenter/tesla/drivers/latest/cuda-toolkit-driver-and-architecture-matrix.html) · [GPU별 후보 해석](optimization-catalog.md#gpu별-후보-해석) · [ninfer-all GPU별 프로필](reference/ninfer-all/docs/device-profiles.md)

## ② Execution — 같은 연산을 어떻게 실행하는가

| 세부 분류 | 기법·구현 예시 | 적용 위치와 비교 기준 |
|---|---|---|
| 커널 작성 방식 | CUDA C++, Triton, CuTe DSL, 직접 작성한 PTX | L1~L3. 구현을 식별하는 속성. 같은 Attention 알고리즘에도 여러 구현이 가능하다 |
| 컴파일·실행 | TorchInductor, CUDA Graph | 컴파일과 그래프 재실행을 구분. Drama 3는 캐시·메모리 고정 조건과 준비 비용 확인 |
| 라이브러리·커널 선택 | cuBLAS, cuDNN, CUTLASS, comfy-kitchen | L1 행렬곱·합성곱 및 L2 Linear. 실제 선택된 연산과 정밀도 기록 |
| Attention 커널 | FlashAttention, SageAttention, Sol, comfy-kitchen INT8 Attention | L3 Attention. H3와 Ideogram의 결과 차이를 모델별로 확인 |
| 저비트 행렬곱 | 압축 해제 후 INT8 연산, NVFP4 Tensor Core, BF16 대체 경로 | L2 Linear·L3 FFN. 파일 비트 수와 실제 곱셈 형식을 분리 |
| 호출 통합·스케줄 | 여러 투영의 커널 호출 통합, 타일·warp 선택, 비동기 복사, GPU별 프로필 | Inkling의 짧은 Decode와 긴 Prefill에서 선택되는 커널과 처리량 |
| 상주·전송 | Block Swap, Expert Cache, 고정 메모리, 표의 RAM·디스크 배치 | H3 블록, Drama 3 전문가, Qwen4 n-gram 표. 상주량·최대 RAM·지연 |
| 메모리 관리 | [ComfyUI Dynamic VRAM](https://blog.comfy.org/p/dynamic-vram-in-comfyui-saving-local) (`comfy-aimdo`) | 실행 중 필요한 가중치와 여유 VRAM에 따라 GPU 상주량 조절. 모델 전환 시간과 최대 RAM·VRAM 비교 |

작성 방식과 범용 도구는 분류 예시다. 개별 모델에 연결된 구현 근거는 [H3](reference/Fizgig/docs/MINIMAX_H3.md), [Inkling 커널](reference/ninfer-all/docs/inkling2.md#L53), [Drama 3](optimization-catalog.md#drama-3-음성-합성), [Qwen4](reference/ninfer-all/docs/qwen4-drafting.md)에 있다.

### 양자화 — 저장 형식과 실행 경로를 연결하는 방법

| 기술 묶음 | ③ 대상과 저장 방식 | ② 실행 시 구분할 사항 |
|---|---|---|
| INT8 ConvRot, W4A4, W4/5/6A8 | Linear별 가중치·활성값 정밀도, 층별 혼합 비트 | 로더·커널의 실제 지원 조합. INT8 Attention은 별도 옵션 |
| NF4, HQQ 4bit | H3 기반 가중치 압축 | 그룹 크기와 블록 전송 중 복원 비용. [Fizgig H3](reference/Fizgig/docs/MINIMAX_H3.md) |
| FP8, MXFP8, NVFP4 | 가중치·스케일 형식과 적용 부위 | 네이티브 연산, 중간 변환, 대체 커널 구분 |
| FITQ 1.0 | H3·MOSS용 2~6비트 계열 파일 | IHaBiS02 전용 노드에서 압축 코드를 INT8로 풀어 연산 |
| FITQ 2.0 | 민감도별 비트 배정·LDLQ 보정. Qwen4·Muse·Inkling 파생 파일 사례 | Morrowmake 변환 도구와 추론 로더를 구분. 세 모델의 대상 엔진 호환은 미확인 |
| QuantFunc | INT4 v3 등 모델별 파일, TE·VAE 가속 대상 | 배포판의 GPU·모델·파일별 지원 확인. 로더 존재와 전용 가중치 배포를 구분 |
| GGUF 계열·혼합 양자화 | UD-IQ4_XS, GSQ-RCO, MACaQ-R, IQ 계열, Q4_K | GGUF는 컨테이너다. 내부 블록별 형식과 실제 커널을 기록 |
| [EXL3](https://github.com/turboderp-org/exllamav3) | [Muse Glimmer 1.5 30B](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-EXL3)·[Qwen4](https://huggingface.co/auryn-macmillan/Qwen4-35B-A3B-EXL3-4.05bpw)의 가중치 압축 | ExLlamaV3에서 가중치당 평균 비트 수에 따른 VRAM 사용량·생성 속도·품질 비교 |
| [W4A16](https://www.reddit.com/r/Qwen_AI/comments/1ycxfx6/qwen435ba3b_on_2x_rtx_3090_w4a16_int4_experts/) | Qwen4 MoE 전문가의 가중치 4비트·활성값 16비트 | RTX 3090 두 장을 쓴 vLLM 사례. 전문가 외의 가중치 정밀도와 GPU 분할 조건을 구분 |
| OrbitQuant STQ, Strata SQ | Qwen4·Muse의 STQ, Inkling의 SQ-10/15/20 | 각 배포 패키지와 로더를 연결. 엔진이 함께 바뀌면 조합 전체의 결과로 기록 |

근거 · [FITQ·QuantFunc·ComfyUI 형식과 파일](optimization-catalog.md#양자화-파일과-실행-도구의-연결) · [언어 모델별 패키지](optimization-catalog.md#언어-모델의-추론-조합) · [Muse 파일 구성](reference/ninfer-all/docs/muse-glimmer.md#L3)

## ③ Architecture — 모델의 어느 부분에 적용하는가

OSI 7계층에 빗대어 모델 아키텍처를 연산부터 모델 전체까지 L1~L7로 나눴다. 각 최적화 기법이 어느 수준에 적용되는지 살펴보기 위해 편의상 정한 분류다. 같은 네트워크도 독립 모델로 보면 L7, 다른 모델의 구성요소로 보면 L6에 해당할 수 있다.

| 수준 | 세부 분류 | 연결되는 기법 |
|---|---|---|
| L1 Operator | 행렬곱, Softmax, 원소별 곱, 정규화 | 저비트 곱셈, 누산 정밀도, 연산 융합 |
| L2 Layer | Linear, Conv, Embedding, Norm | 투영별 양자화, LoRA 적용, 임베딩 표 압축 |
| L3 Submodule | Attention, FFN, 잔차 경로 | 아래 세부 분류 참고 |
| L4 Block | Transformer Block, DiT Block, VAE 내부 블록 | 블록별 비트 배정, 블록 단위 전송·활성값 재사용 |
| L5 Block Stack | 연속 블록 구간, 반복 Core, 후반부 블록 | Token Hourglass, Core 반복 조절, Tail Skip |
| L6 Component | Text Encoder, Vision Encoder, DiT Backbone, VAE Encoder·Decoder | FastCLIP, FastVAE, H3 VAE INT8, Inkling 비전 BF16·Q8_0 |
| L7 Model | 독립 체크포인트의 전체 구조와 변형 | H3·MOSS Base/SFT·Ideogram 등 모델별 호환성, 증류판·병합판 식별 |

### L3의 세부 구조

| 대상 | 구성 | 적용 예 |
|---|---|---|
| Attention | Self·Cross Attention, MHA·GQA, 전역·윈도우 범위 | VEDA는 계산할 영역을 줄인다. FlashAttention·SageAttention은 ②에서 커널별로 관리한다 |
| Dense FFN | 일반 MLP 또는 Gated MLP 한 경로 | Up·Gate·Down 투영 양자화, 결합 실행 |
| MoE FFN | Router → 선택된 Expert → 가중합 | Expert별 양자화·캐시·배치. [Inkling](reference/ninfer-all/docs/inkling2.md#L26)은 128개 중 8개를 선택하고 각 Expert에서 Gated FFN을 실행한다 |
| 잔차·조건 처리 | 잔차 합산, 조건에 따른 변조 | 캐시 재사용 시 입력 조건이 달라지는 지점 확인 |

LoRA는 적용할 Linear를 기준으로 분류한다. [Ideogram 구현](reference/Fizgig/src/fizgig/families/ideogram46.py#L15)처럼 Attention과 FFN 양쪽에 붙을 수 있다. Turbo처럼 스텝 감소를 목적으로 쓰는 어댑터는 ④에도 연결한다.

**LoRA SVD 압축**은 L2 Linear에 붙는 어댑터의 랭크를 낮춰 파일 크기를 줄인다. [MOSS-Image-SFT Mini Turbo](https://civitai.com/models/3077665)는 원본 LoRA를 특이값 분해(SVD)로 압축했다. 압축 효과는 같은 스텝 수에서 원본과 압축본의 파일 크기·로딩 시간·출력 품질로 비교한다.

## ④ Inference — 어떤 단계의 계산을 줄이는가

| 추론 방식·단계 | 기법 | 줄어드는 작업 또는 달라지는 조건 |
|---|---|---|
| AR · Prefill | Context Cache, Prefix 재사용 | 이전 대화와 겹치는 입력의 재계산. 첫 응답 시간 비교 |
| AR · Decode와 검증 | MTP, DFlash2, DMTP, DSpark | 여러 토큰을 예측해 한꺼번에 검증. 입력 길이별 생성 속도·채택량 비교 |
| AR · 병렬 토큰 예측 | [DSpine 계열](https://github.com/Tencent/DSpine) | 여러 위치를 병렬로 예측하면서 인접 위치의 정보를 반영한다. Qwen4용 DSpine2는 같은 입력에서 DFlash2와 채택량·생성 속도 비교 |
| AR · 예측량 조절 | [Adaptive MTP](reference/ninfer-all/docs/recipes.md#L63) | 이전 예측에서 몇 토큰까지 채택됐는지에 따라 다음 회차의 예측 토큰 수 조절. 고정 개수와 비교 |
| AR · 상태 유지 | KV 정밀도 조정, Inkling Loop KV 공유 | 문맥·반복별 KV 저장량. 긴 입력에서 품질 변화 확인 |
| AR · 반복 깊이 | Core 반복 수, Tail Skip, Strata Turbo 계열 | 토큰당 통과하는 블록 수. 응답 변화 확인 |
| Diffusion / Flow · 스텝 구성 | Turbo, pi-H3, Kromoss DMD, Mini Turbo | 전체 스텝 수. 어댑터·병합 여부, Sampler, CFG 조건을 함께 기록 |
| Diffusion / Flow · 조건 계산 | CFG-free, 긍정·부정 조건 일괄 실행 | 한쪽 계산 생략과 두 갈래 동시 실행을 구분. 최대 VRAM 비교 |
| Diffusion / Flow · 스텝 간 예측·재사용 | Spectrum, TeaCache, Cache-DiT | Spectrum은 체비셰프 근사로 일부 스텝을 예측한다. 캐시 방식별 조합 제약 확인 |
| Diffusion / Flow · 해상도 전환 | SPEED, Fizgig Speed Boost | 초반 격자 크기 축소. 전환 시점과 최종 해상도 기록 |
| Diffusion / Flow · 블록 구간 | Token Hourglass, 일부 층 생략 | 한 스텝 안에서 토큰 수 또는 실행 블록 수 감소. 작은 글자·얼굴 손상 확인 |
| 반복 편집 | Fizgig Activation Cache | LoRA 변경 전후 첫 스텝에서 유효한 블록 출력 재사용. 전체 재생성과 비교 |
| 참조 이미지·영상 생성 | [QuantFunc `refs_speedup`](https://github.com/QuantFunc/ComfyUI-QuantFunc/releases/tag/v0.0.20-engine-0.0.26) | H3·MOSS에서 생성 단계에 따라 참조 입력의 계산 범위 조절. 같은 참조 입력으로 생성 시간과 인물·구도 유지 여부 비교 |
| 음성 합성 | 참조 음성 코드 재사용, 여러 대사 일괄 생성 | 같은 화자의 반복 준비 시간과 대사 처리량. 첫 발화와 후속 발화 구분 |

근거 · [입력 재사용](reference/ninfer-all/docs/context-cache.md) · [예측 생성](reference/ninfer-all/docs/qwen4-drafting.md) · [영상·이미지 구현과 조합 제약](optimization-catalog.md#이미지와-영상에서-계산을-줄이는-방식) · [음성 합성](optimization-catalog.md#drama-3-음성-합성)

![Spectrum의 스텝 예측과 SPEED의 해상도 전환](spectrum-speed.svg)

## 모델별 교차 매핑

같은 행에서 **굵은 항목**이 먼저 바꿔 볼 변수다. 나머지 칸은 해당 비교의 조건이나 후속 후보이며, 한 번에 모두 켜는 조합을 뜻하지 않는다.

| 대상 | ① GPU·자원 조건 | ② 실행 구현 | ③ 적용 부위 | ④ 추론 단계 |
|---|---|---|---|---|
| MiniMax H3 | L4 등에서 블록 전송 여부 | INT8 Linear·Attention, VAE INT8 | L3 Attention, L5 DiT, L6 VAE | **Turbo 6단계 전후**. 긴 생성은 Spectrum·SPEED 별도 |
| MOSS-Image | DiT 전체 상주 가능 여부 | W4A8, FITQ 1.0 | L2 Linear, L6 DiT, L7 Base/SFT | **Base + Kromoss DMD 전후**, 이후 SPEED |
| Ideogram 4.6 Dev | QuantFunc 사용 시 SM 확인 | **BF16 ↔ INT8 ConvRot** | L2 Linear, L3 Attention 분리 | 12단계 고정 |
| Drama 3 | VRAM과 호스트 RAM | **INT8 ↔ W4A8**, Expert Cache | L3 MoE FFN | 첫 발화·후속 발화 |
| Qwen4-35B-A3B | 표의 RAM·디스크 위치 | 동일 양자화 파일 유지 | L2 임베딩, L7 예측 모델 조합 | **MTP ↔ DFlash2**, 짧은 입력·긴 입력 |
| Muse Glimmer 1.5 30B | NVFP4 네이티브 경로 여부 | STQ 또는 NVFP4 고정 | L3 Dense FFN, L6 텍스트·비전 | **DFlash2 끔 ↔ 켬** |
| Inkling 2 Mini | A100 80GB 외부 기록 있음 | 동일 GGUF·프로필 유지 | L3 MoE FFN, L5 반복 Core | **DSpark 끔 ↔ 켬**, 이후 Loop KV·Tail Skip |

[H3 조합 제약](optimization-catalog.md#minimax-h3)에서 SGLang의 Spectrum과 TeaCache는 배타적이다. [Qwen4 기록](reference/ninfer-all/docs/qwen4-drafting.md#L3)에서는 입력 길이에 따라 빠른 예측 방식이 바뀌었다. 이런 조건은 해당 모델·구현·작업에 연결해 [실측 결과](benchmark-catalog.md#colab-결과-기록)와 함께 본다.
