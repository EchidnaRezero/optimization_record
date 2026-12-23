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
