# Colab 추론 최적화 기술 목록

2026-12-29 · 검색 기간 2026-12-01~12-29. 현재 구현을 확인하기 위해 이전에 공개된 원본 문서와 코드도 대조했다. 기준은 Fizgig `36c93b6f`와 ninfer-all `1ee63e55e`다.

**모델별 후보 선택 → GPU와 로더 확인 → [공개 실측](benchmark-catalog.md) → [Colab 실험 템플릿](experiment-template.md)**

| 대상 | 먼저 비교할 구성 | 다음 후보 | 채택을 좌우할 결과 |
|---|---|---|---|
| MiniMax H3 영상 | 일반 생성과 Turbo 6단계 | Spectrum, SPEED, VEDA, FITQ | 완성 시간, 동작·얼굴·소리 유지 |
| MOSS-Image | Base에 Turbo 적용 전후 | SPEED, W4A8, FITQ | 글자와 배치, 한 장당 시간 |
| Ideogram 4.6 Dev | 12단계 고정 후 BF16·INT8 ConvRot 비교 | 혼합 W4/5/6A8, FP8, NF4 | 작은 글자와 편집 영역 보존 |
| Drama 3 | 전문가 가중치 INT8과 W4A8 | W6A8, FP8, 캐시 조절 | 첫 음성 대기 시간, 생성 배속, 화자 유지 |
| Qwen4-35B-A3B | 같은 파일에서 MTP와 DFlash2 비교 | 양자화·표 배치·Strata 패키지 | 짧은 코드와 긴 문서에서 각각 첫 응답과 생성 속도 |
| Muse Glimmer 1.5 30B | DFlash2 끄기·켜기 | STQ 3.3/4bit, NVFP4, GSQ-RCO | 메모리와 전체 작업 시간, 지시 이행 |
| Inkling 2 Mini | DSpark 끄기·켜기 | Strata SQ, 루프 조절, Tail Skip | 연속 대화 지연, 정답 변화 |

첫 비교는 Colab에서 시도할 순서에 대한 제안이다. 아래 숫자는 제작자 측정값이며 이 PC나 Colab에서 재측정하지 않았다.

## 이미지와 영상에서 계산을 줄이는 방식

![Spectrum은 일부 단계의 계산을 예측으로 대신하고 SPEED는 앞부분을 작은 해상도에서 계산한다.](spectrum-speed.svg)

그림의 10칸은 원리 설명용이다. 실제 예측 위치와 해상도 전환 시점은 모델과 설정에 따라 달라진다.

| 기법 | 실제로 줄어드는 작업 | 적용 근거와 주의점 |
|---|---|---|
| Spectrum | 앞서 직접 계산한 결과에 체비셰프 다항식을 맞춰 중간 상태를 예측한다. 예측 단계에서 무거운 Transformer 블록을 건너뛴다. | [ComfyUI H3](https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3)와 [SGLang](https://github.com/sgl-project/sglang/blob/main/docs/docs/sglang-diffusion/spectrum.mdx)에서 확인. 두 구현의 설정값은 별개다. |
| SPEED | 초반에는 작은 격자에서 생성하고 세부 묘사가 필요할 때 해상도를 높인다. | [Fizgig H3 Speed Boost](reference/Fizgig/src/fizgig/minimax/speed_boost.py#L1)는 전반부를 가로·세로 절반으로 처리한다. [ComfyUI SPEED Sampler](https://github.com/StanLukuvka/ComfyUI-SPEED-Sampler)는 H3 영상·이미지와 MOSS에 대응한다. 모델·Sampler·스케줄·크기에 맞춰 Sigma Harvest로 보정한다. |
| Turbo·증류 어댑터 | 적은 생성 단계로 결과를 만들도록 학습된 가중치를 적용한다. | 단계 수, CFG, Sampler, 강도를 모델별 권장 조합으로 비교한다. |
| VEDA Sparse Attention | H3에서 필요한 영역 중심으로 Attention을 계산한다. | [VEDA](https://github.com/veda-sparse/Veda-on-ComfyUI)는 SM80 이상에서 커널을 자체 점검한다. SageAttention과 함께 쓸 때 VEDA가 맡지 않는 호출이 Sage로 간다. |
| Token Hourglass | H3의 중간 블록에서 토큰을 합쳐 처리한다. | [ComfyUI H3 Hourglass](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass). 고해상도에서 작은 얼굴·글자·빠른 움직임 확인. 제작자 수치는 샘플링 구간만 측정했다. |
| Activation Cache | LoRA 슬라이더를 조정했을 때 첫 단계의 변경되지 않은 블록 결과를 재사용한다. | [Fizgig Workbench](reference/Fizgig/docs/drivers/ABILITIES.md#L66)의 편집 기능. [전체 재생성과 결과 일치](reference/Fizgig/docs/drivers/CHECKLIST.md#L55)를 확인한다. |

### MiniMax H3

- **짧은 생성** — [Fizgig Studio](reference/Fizgig/docs/MINIMAX_H3.md#L200)는 Turbo 1.0·4단계와 0.75·6단계를 구분한다. [IHaBiS 배포본](https://huggingface.co/IHaBiS/MiniMax-H3-FITQ/raw/main/README.md)에는 pi-H3 2·4단계를 미리 병합한 파일도 있다. 병합 여부를 먼저 확인한다.
- **긴 생성** — [SGLang H3](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/diffusion/MiniMax/MiniMax-H3.mdx)의 RTX 4090, 50단계 사례는 BF16+FlashAttention 1,008.6초에서 Spectrum 적용 후 285.3초, Sage→Sol 혼합 구성과 Spectrum에서 219초였다. 4~6단계 Turbo의 예상 배속으로 쓰기 어렵다.
- **조합 제한** — SGLang에서 Spectrum과 TeaCache는 배타적이다. H3에서는 Cache-DiT, `quality="high"`, SP 2 이상과도 함께 쓸 수 없다. ComfyUI H3의 Spectrum과 Turbo는 병용할 수 있지만 제작자는 구도·동작·세부 묘사 변화가 커졌다고 보고했다.
- **메모리와 커널** — [Fizgig](reference/Fizgig/docs/MINIMAX_H3.md#L226)의 INT8 선형 연산, INT8 Attention, 영상 VAE 변환은 별도 구간이다. 메모리가 모자라면 INT8을 유지한 블록 전송과 NF4를 비교한다. SGLang은 DiT와 텍스트 인코더를 따로 옮기거나 Qwen3-VL GGUF, 소형 인코더와 ClipProj를 선택할 수 있다. 소형 인코더는 입력 해석도 바꿀 수 있다.

### MOSS-Image

- [Fizgig 모델 설정](reference/Fizgig/src/fizgig/families/moss_image.py#L271)에는 Base용 Kromoss DMD 8단계와 [미리보기 설정](reference/Fizgig/src/fizgig/families/moss_image.py#L339)이 있다. SFT용 [Mini Turbo 3·4·8단계](https://civitai.com/api/v1/models/3077665)는 별도 파일이다.
- [SGLang MOSS](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/diffusion/OpenMOSS/MOSS-Image.mdx)는 단일 GPU에 BF16 DiT가 상주하는 조건에서 긍정·부정 조건 두 갈래를 한 번에 실행하는 경로가 있다. 일부 층을 건너뛰는 설정은 결과도 바꾼다.
- [IHaBiS](https://huggingface.co/IHaBiS/MOSS-Image-FITQ/raw/main/README.md)는 Base·SFT용 FITQ 1.0, W4A8+LDLQ, INT8 ConvRot을 구분한다. W4A8은 해당 형식을 지원하는 일반 ComfyUI 로더, FITQ는 전용 노드를 쓴다.

### Ideogram 4.6 Dev

- [Fizgig 코드](reference/Fizgig/src/fizgig/families/ideogram46.py#L191)에서 RTX 5090·1024²·12단계·INT8 기반 모델의 Attention 변경은 5.10초에서 4.85초로 줄었다. 출력 차이를 감안해 해당 옵션은 제공하지 않는다. INT8 가중치와 INT8 Attention을 구분하는 사례다.
- [SGLang 4.6 Dev](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/diffusion/Ideogram/Ideogram4.mdx)의 비교 대상은 BF16, 행별 스케일 FP8 가중치, 혼합 NF4다. [ComfyUI 혼합 정수 모델](https://civitai.com/api/v1/models/3078955)은 층마다 W4A8·W5A8·W6A8을 배정한다. W는 가중치, A는 연산 입력의 비트 수다.
- [QuantFunc](https://github.com/QuantFunc/ComfyUI-QuantFunc)는 12단계 CFG-free 생성과 다중 참조 편집을 지원한다. 모델 로더 지원만으로 전용 INT4 v3 가중치가 있다고 판단하지 않는다.

## 양자화 파일과 실행 도구의 연결

| 구현 | 대상으로 확인한 범위 | Colab에서 확인할 조건 |
|---|---|---|
| [ComfyUI 형식](https://github.com/Comfy-Org/ComfyUI/blob/master/QUANTIZATION.md) · [comfy-kitchen](https://github.com/Comfy-Org/comfy-kitchen) | INT8 ConvRot, ConvRot W4A4, 비대칭 W4A8, W6A8, FP8, MXFP8, NVFP4 | 체크포인트의 저장 비트와 실제 곱셈 정밀도를 따로 기록한다. NVFP4·MXFP8 네이티브 경로는 G4에서 먼저 확인한다. |
| [QuantFunc](https://github.com/QuantFunc/ComfyUI-QuantFunc) | H3·MOSS·Ideogram용 로더. INT4 v3, INT8/A8W4/NVFP4 입력, FastCLIP, FastVAE, 참조 편집 가속은 모델별 지원표를 따른다. | 배포판 지원 목록에 L4의 SM89와 G4의 SM120이 있다. A100의 SM80은 빠져 있어 후보에서 보류한다. |
| [IHaBiS02 ComfyUI-FITQ](https://github.com/IHaBiS02/ComfyUI-FITQ) | **FITQ 1.0**. H3와 MOSS용 파일이 있다. 2·2.5·3·3.5·4·5·6비트 코드를 지원한다. | SM80 이상 CUDA 구현. 압축 코드를 INT8 단위로 풀어 행렬 연산을 한다. Ideogram 4.6용 배포본은 미확인이다. |
| [Morrowmake FITQ](https://github.com/Morrowmake/fitq) | **FITQ 2.0**. 가중치 저장 규격과 양자화 도구다. 민감도별 비트 배정, LDLQ 오차 보정, 변환 후 복구를 제공한다. | SM80 이상은 변환 도구의 요건이다. 추론에는 모델 구조·컨테이너 버전·파일 형식이 맞는 엔진이 따로 필요하다. |

[Qwen4 2.75 bpw](https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ2-2.75bpw/raw/main/README.md), [Muse Glimmer 3.8 bpw](https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw/raw/main/README.md), [Inkling 3.5 bpw 파생 모델](https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw/raw/main/README.md)은 파일 공개 사례다. 세 파일 모두 ninfer-all·SGLang·Strata에 그대로 들어간다는 근거는 확인하지 못했다. 가중치 자체를 수정한 파생 모델은 원본과의 양자화 단독 비교에서 분리한다.

## Drama 3 음성 합성

[ComfyUI-Drama3](https://github.com/PedroMarinhoDev/ComfyUI-Drama3)는 자주 호출되는 전문가 가중치를 GPU에 보관하고 나머지는 시스템 RAM에 둔다. 다음은 제작자가 RTX 4090의 24GB 조건에서 보고한 값이다.

| 전문가 가중치 | 파일 크기 | 시스템 RAM 추정 | [실시간 대비 생성 배속](https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI) |
|---|---:|---:|---:|
| FP8 | 38.6GB | 약 48GB | 2.7× |
| INT8 | 38.7GB | 약 48GB | 2.7× |
| W6A8 | 32.7GB | 약 40GB | 3.2× |
| W4A8 | 24.6GB | 약 32GB | 3.8× |

먼저 Colab에서 실제 할당된 시스템 RAM을 확인한다. 같은 대본·참조 음성으로 첫 발화와 후속 발화를 나누고, GPU 캐시 크기인 `expert_cache_gb`와 메모리 고정 옵션 `pin_experts`를 기록한다. 여러 대사를 동시에 생성하는 `lines_at_once`와 `voice_guidance`는 CUDA Graph 경로에 필요한 메모리 고정과 캐시 조건을 확인한다.

위 ComfyUI 구현의 마지막 저장소 갱신은 2026-11-13이다. 별도 실행 경로로 [ggml-org GGUF](https://huggingface.co/ggml-org/drama-3-GGUF)와 [CTranslate2](https://github.com/OpenNMT/CTranslate2/blob/master/docs/guides/drama3.md)가 있다. CTranslate2는 같은 음성 코덱을 사용할 때 참조 음성 코드를 재사용할 수 있다. 같은 화자로 대본만 바꿀 때 비교할 항목이다.

## 언어 모델의 추론 조합

| 모델 | ninfer-all | SGLang | Strata |
|---|---|---|---|
| Qwen4-35B-A3B | [UD-IQ4_XS·GSQ-RCO·MACaQ-R·OrbitQuant STQ](reference/ninfer-all/docs/recipes.md#L360). [MTP·DFlash2·DMTP](reference/ninfer-all/docs/qwen4-drafting.md). n-gram 표의 형식과 저장 위치도 기록 | [RTX PRO 6000용 NVFP4+DFlash2](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/Qwen/Qwen4-35B-A3B.mdx). PLE 임베딩 표의 배치 확인 | [Compact·Balanced·Ultra](https://github.com/Niko1221/Strata/blob/main/docs/QWEN4_35B.md). CUDA에서 전문가 일부를 RAM에 둘 수 있음 |
| Muse Glimmer 1.5 30B | [NVFP4·STQ 4/3.3bit와 DFlash2](reference/ninfer-all/docs/muse-glimmer.md#L15) | [일반 생성과 DFlash-2](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/Meta/MuseGlimmer1.5.mdx). 대상 모델과 함께 쓰는 예측 모델의 정밀도 확인 | [GSQ-RCO IQ2_XS~IQ3_S, UD, Meta INT4-Q4_K](https://github.com/Niko1221/Strata) |
| Inkling 2 Mini | [DSpark와 비전 인코더 BF16·Q8_0](reference/ninfer-all/docs/inkling2.md). [A100 80GB 실측](reference/ninfer-all/docs/inkling-results.md#L622) | [기본 생성과 DSpark](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini.mdx). 가변 루프 모델은 반복 횟수와 KV 공유 선택 | [SQ-10·15·20](https://github.com/Niko1221/Strata) 및 [Turbo·Turbo Max](https://github.com/Niko1221/Strata/blob/main/docs/INKLING_TURBO.md). 뒷부분 계산을 생략해 답이 달라질 수 있음 |

- **짧은 질문과 긴 문서** — [Qwen4 실측](reference/ninfer-all/docs/qwen4-drafting.md#L3)에서 GSQ-RCO IQ2_S는 512토큰에 DFlash2 6개, 32,768토큰에 MTP 6개가 앞섰다. 두 입력 길이의 결과를 따로 둔다.
- **연속 대화** — [이전 입력 재사용](reference/ninfer-all/docs/context-cache.md)으로 줄어든 첫 응답 대기 시간과 전체 대화 시간을 본다. KV 정밀도는 문맥 저장 공간, 전문가 배치는 가중치 저장 공간에 영향을 준다.
- **GPU별 연산 선택** — [내장 프로필과 재측정 경로](reference/ninfer-all/docs/device-profiles.md)를 구분한다. Colab에서 GPU가 바뀌면 기존 측정값의 적용 조건을 확인한다.

## GPU별 후보 해석

[NVIDIA 장치표](https://developer.nvidia.com/cuda-gpus)와 [Colab의 G4 안내](https://github.com/googlecolab/colabtools/issues/6076)를 기준으로 L4는 SM89, A100 40·80GB는 SM80, G4가 RTX PRO 6000 Blackwell이면 SM120이다. 같은 연산 세대에서도 여유 VRAM과 호스트 RAM에 따라 실행 가능한 조합이 달라진다.

- **L4** — H3와 Drama 3는 모델을 불러온 뒤 실제로 남는 메모리와 RAM 전송부터 확인한다. RTX 4090의 24GB 사례를 속도 예상치로 쓰지 않는다.
- **A100 40·80GB** — 두 용량에 공통인 설정부터 비교한다. 80GB에서 전체 상주가 가능해지면 그 결과를 별도 기록한다.
- **G4** — SGLang의 RTX PRO 6000 예제와 Blackwell 전용 커널을 우선 후보로 둔다. 다른 세대에서 변환 후 실행하는 경로와 구분한다.
