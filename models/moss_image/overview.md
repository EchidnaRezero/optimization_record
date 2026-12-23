# MOSS-Image — Overview

> 상세 구동 스펙·외부 웨이트 출처: [model_info.md](model_info.md) · 트러블슈팅: [issues.md](issues.md)

## GPU별 검증된 실행 조합

| GPU | 상태 | 엔진 · 기법 조합 | Peak VRAM | 속도 | 품질 | 레시피 | 실험 HTML |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Colab L4 (24GB)** | `verified_run` | `ComfyUI` (`--disable-dynamic-vram`) + `torch cu130` + `moss_image_base_int8_convrot` + `qwen3.5_9b_int8_convrot` + `flux2-vae` (`comfy_kitchen` CUDA INT8) | 5.86 GiB (`6,001 MiB`) | ~28.5–31 s / image *(미최적화 대비 6~7.5배)* | 육안 검증 통과 | [l4_comfyui_t2i_official.json](recipes/l4_comfyui_t2i_official.json) | [report.html](../../experiments/moss-image__l4__2026-12/report.html) |

## 바로 쓰는 핵심 주의사항

- `torch cu130` 이상 필수 (`cu126`은 INT8 커널 비활성화로 ~186s로 6배 저하).
- `--disable-dynamic-vram` 필수 (미지정 시 ~232s로 7.5배 저하).
- 외부 웨이트(Diffusion / Text Encoder / VAE)와 커스텀 노드 출처는 [model_info.md](model_info.md) 및 [comfyui.md](../../docs/reference/engines/comfyui.md) 참조.
