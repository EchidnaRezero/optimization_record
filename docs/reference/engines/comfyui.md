# ComfyUI — Engine & Colab Optimization Reference

> 전체 모델별 공식 웨이트 출처: [comfyui_weights_ref.md](comfyui_weights_ref.md) · 커스텀 노드 출처: [comfyui_nodes_ref.md](comfyui_nodes_ref.md)

## 1. 검증된 필수 최적화 옵션 (Colab L4 기준 실측)

| 항목 | 필수 설정 | 미적용 시 현상 (실측) | 근거 |
| --- | --- | --- | --- |
| **PyTorch CUDA 빌드** | `cu130` 이상 (`--index-url https://download.pytorch.org/whl/cu130`) | `cu126`에서 ComfyUI 0.47+ (`comfy_kitchen`)이 Turing/Ada(L4 SM 8.9) CUDA/Triton INT8 커널을 비활성화해 `eager` 폴백 → **~186s vs ~31s (6배 저하)** | `comfy_server.log`: `comfy_kitchen backend cuda: {'available': True, 'disabled': False}` 확인 필수 |
| **Dynamic VRAM 비활성화** | `--disable-dynamic-vram` | L4에서 동적 오프로딩 반복으로 **~232s → ~31s (7.5배 저하)** | MOSS-Image + Spectrum + LoRA 워크플로우 실측 |

## 2. MOSS-Image + Spectrum 주요 커스텀 노드

- `https://github.com/sorryhyun/ComfyUI-MOSS-Toolkit.git` (`MOSSImageLoader`, `MOSSLoRA`)
- `https://github.com/sorryhyun/ComfyUI-Spectrum-KSampler.git` (`MossSpectrumKSampler`)
- `https://github.com/Rkkss/ComfyUI-Spectrum-MOSS.git`
- `https://github.com/kijai/ComfyUI-KJNodes.git` (`MOSS-Image Prompt Weight` / `MOSS-Image Prompt Builder KJ`)

## 3. GPU별 권장 ComfyUI 모델 매핑 (`unverified_ref`, `ComfyUI-Colab-Milestones` 기준)

| GPU | 권장 대상 | 비고 |
| --- | --- | --- |
| **T4 16GB** | Anima 기본 T2I (1장) | 포즈·참조는 단계별 분리 통과 후 조합 |
| **L4 24GB** | MOSS-Image (INT8), Krea 2 Turbo (FP8), Qwen-Image-2.1 (INT8), MiniMax H3 (INT8, 960×544, 124f, Turbo 8-step) | 무거운 깊이/편집은 1MP 안팎·배치 1부터 |
| **A100 40/80GB · G4 96GB** | LTX 2.5 영상(BF16 Motion Track / Ingredients), MiniMax H3 다중 참조·이미지 편집 | 40GB에서 BF16 부담 시 80GB/G4 또는 오프로드 |
