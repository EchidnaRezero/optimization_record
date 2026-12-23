# MOSS-Image — Model Info

- **아키텍처 계열**: DiT (`Comfy-Org/MOSS-Image`, 42 Transformer blocks × 24 attention heads)
- **검증 런타임**: `ComfyUI`, `torch 2.14.1+cu130`, `comfy_kitchen` CUDA INT8 커널 (Colab L4 24GB)

## 외부 웨이트 의존성 (ComfyUI INT8 구성)

| 구성 요소 | 파일명 | 출처 (공식 HF 리포지토리) | ComfyUI 배치 경로 |
| --- | --- | --- | --- |
| Diffusion (DiT) | `moss_image_base_int8_convrot.safetensors` | `Comfy-Org/MOSS-Image` | `models/diffusion_models/` |
| Text Encoder | `qwen3.5_9b_int8_convrot.safetensors` | `Comfy-Org/MOSS-Image` | `models/text_encoders/` |
| VAE | `flux2-vae.safetensors` | `Comfy-Org/MOSS-Image` (Flux2 VAE) | `models/vae/` |
| *(선택)* LoRA | 외부/사용자 LoRA `.safetensors` | 별도 출처 명시 필요 (공개 레시피에서는 제외) | `models/loras/` |

## 실측 자원 기준 (L4 24GB)

- Peak VRAM: `5.86 GiB` (`6,001 MiB`)
- 생성 속도: `~28.5 s / image` (단일 이미지 기준)

## 전체 흐름 및 구조

```text
프롬프트 ─ 채팅 템플릿 감싸기 → Qwen3.5-9B (마지막 층, 최종 norm) → [B, L, 4096]
  → 텍스트 refiner (사영 + 텍스트 전용 양방향 블록 2개) → 텍스트 토큰 [B, L, 3072]
노이즈 latent x_t [B, 128, h, w] → 펼쳐서 사영 → 이미지 토큰 [B, N, 3072]
  → [이미지 | 텍스트] 한 시퀀스 → DiT 블록 42개 → 이미지 토큰만 → velocity v [B, 128, h, w]
타임스텝 σ → 임베딩 → 공유 변조 벡터 6개 (42개 블록 공통)
```

- **규모 & 블록**: DiT 블록 42개, 폭 3072, 헤드 24개(`head_dim=128`), FFN 폭 8192(약 5B 파라미터). pre-norm 잔차 구조(RMSNorm + 공유 AdaLN 변조 → QK-norm + 4축 RoPE 어텐션 → 소프트캡 게이트 MLP).
- **dtype 특성**: `supported_inference_dtypes`에 `torch.float16`이 없어 `--fast fp16_accumulation`의 `PRIORITIZE_FP16=True` 강제 전환에 면역.
- **출력 & VAE**: velocity `v` 예측 (`x0 = x_t − σ·v`). Flux2 VAE는 1/8 해상도 32채널 latent를 2×2 패킹해 1/16 해상도 128채널로 변환하므로 **이미지 토큰 1개 = 원본 16×16 픽셀**.
- **토큰 시퀀스**: `[이미지 N개 | 텍스트 L개]` 양방향 단일 시퀀스 (DiT 내부 추가 패치화 없음, 행 우선 전개, 패딩 없음). 4축 RoPE(참조 이미지 번호, 시퀀스 위치, 행, 열).

## ComfyUI 주요 코드 경로

기준 커밋: `da8bd08e48deee74d9f6c3bc00aed365b00ec209`

- `comfy/ldm/moss_image/model.py`: DiT 본체 (refiner, 42개 블록, 공유 변조, 4축 RoPE, 최종 출력)
- `comfy/text_encoders/moss_image.py`: 채팅 템플릿 및 텍스트 인코더 설정
- `comfy/text_encoders/qwen35.py`: Qwen3.5 텍스트 인코더 모델 및 토크나이저 래퍼
