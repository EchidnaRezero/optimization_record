# GPU별 추론 실측

[Colab 실험 템플릿](experiment-template.md) · [모델별 구현과 호환성](optimization-catalog.md) · [기술 분류](optimization-layers.md)

2026-12-30 확인 · Fizgig `432aa125` · ninfer-all `d752600c` · 아래 결과는 외부 공개 실측이며 Colab 재측정값은 아직 없다.

## L4와 A100의 공개 기록

[L4 24GB](reference/ninfer-all/docs/gpus.md#L145)는 ninfer-all에 GPU 프로필이 있지만 해당 표에 모델별 실측 기록은 없다. A100은 같은 용량이라도 PCIe와 SXM4를 구분했다.

| GPU | 모델·출처 | 비교 조건 | 결과 |
|---|---|---|---|
| A100 PCIe 40GB · 250W | [Muse Glimmer 1.5 30B](reference/ninfer-all/docs/muse-glimmer.md#L700) | DFlash2 최대 7개, 확률 기준 미사용 → 0.7 | 생성 속도는 입력 4,097토큰에서 126.9 → 121.4 tok/s, 64,000토큰에서 121.9 → 131.7 tok/s |
| A100 PCIe 80GB · 300W | [Muse Glimmer 1.5 30B](reference/ninfer-all/docs/muse-glimmer.md#L726) | 같은 설정 | 입력 4,097토큰에서 136.8 → 129.5 tok/s, 64,000토큰에서 131.7 → 141.5 tok/s |
| A100 SXM4 40GB | [Inkling 2 Mini](reference/ninfer-all/docs/inkling-results.md#L235) | UD-IQ4_XS, DSpark, MXFP8 KV, 입력 114,754토큰. 커널 변경 전후 빌드 비교 | 입력 처리 2,270 → 2,450 tok/s |
| A100 SXM4 80GB | [Inkling 2 Mini](reference/ninfer-all/docs/inkling-results.md#L666) | 384토큰 글쓰기, DSpark 끔 → 켬 | 105.7 → 123.1 tok/s, 출력 일치 |
| A100 PCIe 80GB | [Inkling 2 Mini](reference/ninfer-all/docs/inkling-results.md#L682) | 같은 글쓰기, DSpark 끔 → 켬 | 105.0 → 122.1 tok/s, 출력 일치 |
| A100 SXM4 80GB | [Inkling 2 Mini](reference/ninfer-all/docs/inkling-results.md#L637) | ninfer-all / llama.cpp | 2,048토큰 입력 처리 2,388 / 1,249 tok/s. 10,000토큰 입력 후 생성 91.5 / 46.1 tok/s |

**Muse는 입력 길이에 따라 유리한 설정이 바뀌었다.** 두 카드 모두 짧은 요약에서는 확률 기준을 끈 쪽이, 긴 요약에서는 `--draft-min-p 0.7`이 빨랐다. [측정 조건](reference/ninfer-all/docs/muse-glimmer.md#L759)은 NVFP4 가중치, FP16 KV, 이전 입력 재사용 없이 설정당 1회다. 두 카드의 전력 한도도 달라 용량만의 효과를 분리할 수 없다.

## 소비자용 GPU별 공개 실측

### 이미지·영상·음성

| GPU | 모델·실측 출처 | 작업 조건 | 설정별 결과 |
|---|---|---|---|
| RTX 3080 Ti 12GB | [MOSS-Image SFT](https://zenn.dev/currnya/articles/comfyui-moss-image?locale=en) | INT8, 1024×1024, 50단계, CFG 3 | 요청 접수부터 완료 감지까지 67.65초. 한 장 측정 |
| RTX 3090 24GB | [Ideogram 4.6 Dev](https://www.reddit.com/r/comfyui/comments/1ynzc7t/ideogram_46_image_edit_on_a_single_rtx_3090_int8/) | INT8 ConvRot, 12단계, 로딩 후 짧은 지시로 이미지 편집 | Magic Prompt 켬 약 60초, 끔 약 10초. 켜면 지시문을 확장하는 시간 포함 |
| RTX 4090 24GB | [MiniMax H3 · SGLang](https://github.com/sgl-project/sglang/blob/main/docs/cookbook/diffusion/MiniMax/MiniMax-H3.mdx) | 50단계, 전체 생성 시간 | FlashAttention에서 BF16 1,008.6초, INT8 ConvRot 718.5초, 같은 INT8에 Spectrum 추가 285.3초. INT8에 Sage→Sol과 Spectrum 설정을 함께 바꾸면 219.0초 |
| RTX 4090 24GB | [MOSS-Image SFT](https://zenn.dev/currnya/articles/comfyui-moss-image?locale=en) | INT8, 8단계 LoRA, 768×1152 또는 1536×1024 | 로딩 후 두 번째 이미지부터 서버 처리 시간 2.46~3.31초/장. 관측한 GPU 메모리 사용량의 최댓값은 작업별 15.1~18.2GB |
| RTX 4090 24GB | [Drama 3 · ComfyUI](https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI) | 전문가 가중치를 시스템 RAM에 두고 GPU에 캐시 | 실시간 대비 FP8·INT8 2.7×, W6A8 3.2×, W4A8 3.8×. [파일 크기와 RAM 조건](optimization-catalog.md#drama-3-음성-합성) |
| RTX 5070 12GB | [MiniMax H3 · VEDA](https://github.com/veda-sparse/Veda-on-ComfyUI) | 1344×768, 124프레임, Turbo LoRA 8단계 | 8단계 합계는 ComfyUI 기본 342초, SageAttention 231초, VEDA INT8 130초(희소도 90%) |
| RTX 5070 Laptop | [MOSS-Image · SPEED](https://github.com/StanLukuvka/ComfyUI-SPEED-Sampler) | 1344×768, 20단계, CFG 5 | 기본 22초, 자동 3단계 전환 18초, 전반 10단계를 절반 해상도로 실행하면 14초 |
| RTX 5090 32GB | [MiniMax H3 · Token Hourglass](https://github.com/alisson-anjos/ComfyUI-H3-Hourglass) | 2048×1152, 124프레임, 동일 프롬프트·시드·Turbo LoRA, 6단계 | 샘플링만 측정. 기차역 장면에서 기본 151.1초 → Hourglass 81.5초 |
| RTX 5090 32GB | [MiniMax H3 · Fizgig](reference/Fizgig/docs/MINIMAX_H3.md#L228) | 첫·끝 프레임 고정, 1024×1024, 56프레임, 6단계 | 전체 상주 시 메모리 부족. 18개 블록을 RAM에서 순차 전송해 약 80초에 완성, 최대 23GB |
| RTX 5090 32GB | [MiniMax H3 · Fizgig](reference/Fizgig/docs/MINIMAX_H3.md#L226) | 512×512, 124프레임, 6단계 | 5초 영상의 샘플링 약 11초, 최종 변환 약 3초 |
| RTX 5090 32GB | [MiniMax H3 · Fizgig](reference/Fizgig/docs/MINIMAX_H3.md#L230) | 1024×1024, 56프레임 | INT8 Attention 적용 전 약 83초 → 적용 후 약 58초. 슬라이더 조작에서는 체감 차이 없음 |
| RTX 5090 32GB | [Ideogram 4.6 Dev · Fizgig](reference/Fizgig/src/fizgig/families/ideogram46.py#L191) | INT8 가중치, 1024×1024, 12단계 | INT8 Attention 적용 전 5.10초 → 적용 후 4.85초. 기준 렌더 대비 34 dB로 미채택 |

[H3 슬라이더 편집](reference/Fizgig/docs/MINIMAX_H3.md#L228)에서는 INT8 → NF4로 바꾸면 한 번 조정한 뒤 대기가 3.6초 → 2.2초, 기반 모델 크기가 약 22GB → 11GB로 줄었다. 제작자가 보고한 NF4 기반 모델 오차는 9.5%다.

### 언어 모델

[ninfer-all의 단일 GPU 비교](reference/ninfer-all/docs/gpu-comparison.md#L3)에서 각 칸은 **첫 토큰까지 걸린 시간(초) / 이후 생성 속도(tok/s)**다. Python 코드 작성 요청에 입력 1,024토큰, 출력 최대 1,024토큰을 사용했다. 서버가 예측 방식을 자동 선택한 기본 설정으로 각 조합을 한 번씩 측정했다.

| GPU | [Qwen4-35B-A3B · GSQ-RCO IQ2_S](reference/ninfer-all/docs/gpu-comparison.md#L111) | [Muse Glimmer 1.5 30B · NVFP4 + DFlash2](reference/ninfer-all/docs/gpu-comparison.md#L298) | [Inkling 2 Mini · UD-IQ4_XS + DSpark](reference/ninfer-all/docs/gpu-comparison.md#L135) |
|---|---:|---:|---:|
| RTX 3090 24GB | 0.15 / 339 | 0.94 / 246 | 0.32 / 214 |
| RTX 4090 24GB | 0.11 / 530 | 0.46 / 349 | 0.18 / 303 |
| RTX 5080 16GB | 0.10 / 475 | 17.98 GiB 파일이 VRAM 초과 | 0.25 / 251 |
| RTX 5090 32GB | 0.09 / 711 | 0.14 / 541 | 0.13 / 364 |

Qwen4와 Inkling은 RTX 5080에서 전문가 가중치 일부를 시스템 RAM에 두고, 나머지 세 카드에서는 GPU에 상주시켰다.

| GPU | 모델·실측 출처 | 비교 조건 | 생성 속도(tok/s) |
|---|---|---|---|
| RTX 3090 24GB × 2 | [Qwen4-35B-A3B · vLLM](https://www.reddit.com/r/Qwen_AI/comments/1ycxfx6/qwen435ba3b_on_2x_rtx_3090_w4a16_int4_experts/) | W4A16 전문가, GPU당 280W, 단일 요청. MTP-2 → DFlash2 구성 비교 | 코드 343 → 513, 일반 글 274 → 249 |
| RTX 5090 32GB | [Muse Glimmer 1.5 30B · EXL3](https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-EXL3) | 가중치당 평균 5비트 → 4비트 → 3비트. 가중치 메모리 15.60 → 12.67 → 9.74 GiB | 4K 문맥 73.7 → 83.8 → 93.3, 32K 문맥 72.6 → 81.0 → 91.4 |

[Qwen4의 RTX 4090 결과](reference/ninfer-all/docs/gpu-comparison.md#L119)에서 코드 작성과 64,000토큰 문서 요약은 첫 응답까지 각각 0.11초와 4.94초, 이후 생성은 530과 440 tok/s였다. 입력 길이와 작업이 함께 달라졌다.

## 다른 모델에서 확인한 옵션 조합

### A100 40GB에서 양자화와 예측 생성을 함께 바꾼 결과

[Ternary Bonsai 2.5 27B 실측](reference/ninfer-all/docs/performance/bonsai-2-5-2026-11.md#L358) · A100-SXM4 40GB · 32,768토큰 문맥 한도에서 짧은 대화 · 단위 tok/s

| 가중치 형식 | 예측 생성 끔 | 세 토큰을 미리 예측하는 MTP 3 |
|---|---:|---:|
| PTQ1_0 | **114.1** | 149.6 |
| PQ2_0 | 106.5 | **219.7** |

MTP를 끄면 PTQ1_0이, 켜면 PQ2_0이 빨랐다. MTP 3의 예측 채택률은 각각 0.50과 0.51이었다.

### GPU별 내장 프로필

[Gemma 4 26B-A4B QAT Q4_0](reference/ninfer-all/docs/performance/gguf-cards-2026-11.md#L13)으로 3,655토큰을 읽을 때 기본 연산 루프에서 내장 프로필로 바꾸면 A100 SXM4 40GB에서 5,740 → 6,980 tok/s, 80GB에서 5,790 → 7,260 tok/s였다. 두 방식의 평균 NLL은 같았다.

