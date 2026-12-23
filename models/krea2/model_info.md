# Krea 2 — Model Info

- **아키텍처 계열**: DiT (`Comfy-Org/Krea-2`, Raw / Turbo)
- **주의할 아키텍처 특성**:
  - `supported_inference_dtypes = [torch.bfloat16, torch.float16, torch.float32]` 선언으로 인해 ComfyUI `--fast fp16_accumulation` 사용 시 `PRIORITIZE_FP16=True`가 `compute_dtype`을 BF16 → FP16으로 묵시적 전환함.
  - Massive Activations(`~1,920`) 특성으로 FP16 누적 시 고주파 노이즈·구조 환각이 발생하므로 반드시 BF16 compute 유지 필요.
- **외부 웨이트 출처**: [comfyui_weights_ref.md](../../docs/reference/engines/comfyui_weights_ref.md)의 `Krea2` 섹션 참조 (`Comfy-Org/Krea-2`).
