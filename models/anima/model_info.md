# Anima — Model Info

- **아키텍처 계열**: DiT (`circlestone-labs/Anima`, cross-attention 기반 T2I, 약 2B + LLMAdapter 약 0.13B)
- **검증 런타임**: ComfyUI, `PyTorch 2.14.1+cu130`, `comfy-kitchen 0.2.42`, Colab L4 24 GB (`sm_89`)

## 전체 흐름 및 구조

```text
prompt ─┬─► Qwen 토크나이저 ─► Qwen3-0.6B ─► Qwen hidden [1, Lq, 1024] ──┐ (K/V)
        │                                                                 ▼
        └─► T5 토크나이저 ─► T5 토큰 id ─► 임베딩 테이블 ─► LLMAdapter (query, 6블록)
                                                             │ × 프롬프트 가중치 → 512까지 0 패딩
                                                             ▼
                                                   ctx [B, L, 1024] (모든 블록 cross-attn 입력)

x_t (latent) ─► 2×2 패치 임베딩 ─► 이미지 토큰 [B, N, 2048] ─► Block × 28 ─► FinalLayer ─► v
σ ─► 타임스텝 임베딩 ─► 모든 블록과 FinalLayer의 adaLN

v ─► x0 = x_t − σ·v ─► Wan2.1 VAE decode ─► 이미지
```

- **블록 구성**: 28개 블록, `hidden=2048`, `heads=16`, `head_dim=128`. 각 블록은 `LayerNorm → shift·scale → Self-Attn (3D RoPE) → Cross-Attn (텍스트 ctx) → MLP` 순서의 pre-norm adaLN 잔차 구조.
- **텍스트 인코더 & 어댑터**: Qwen3-0.6B(단방향, 최종 RMSNorm 출력)가 K/V를 제공하고, T5 임베딩 테이블(인코더 없음)을 query로 하는 6블록 `LLMAdapter`가 T5 토큰 위치별 `ctx`를 생성함.
- **출력 & VAE**: rectified-flow velocity `v` 예측 (`x0 = x_t − σ·v`, `σ ∈ [0, 1]`). Wan2.1 VAE는 16채널, 공간 8배 축소.
- **토큰 시퀀스**: latent `(16 × h × w)`를 2×2 패치로 묶어 `(h/2)×(w/2)` 그리드로 펼침 (`1024×1024` 기준 `64×64 = 4,096` 이미지 토큰). 텍스트 `ctx`는 `max(512, Lt)`까지 0 패딩되며 DiT 내부에서 갱신되지 않음.
- **아키텍처 주의사항**: `supported_inference_dtypes = [torch.bfloat16, torch.float16, torch.float32]` 선언으로 ComfyUI `--fast fp16_accumulation` 사용 시 `PRIORITIZE_FP16=True`가 FP16 로드를 강제해 37% 속도 저하가 발생함 ([issues.md](issues.md)).

## ComfyUI 주요 코드 경로

기준 커밋: `da8bd08e48deee74d9f6c3bc00aed365b00ec209`

- `comfy/ldm/cosmos/predict2.py`: DiT 본체(블록·어텐션·adaLN·패치 임베딩·RoPE·FinalLayer)
- `comfy/ldm/anima/model.py`: `LLMAdapter` 및 Anima 통합 모델
- `comfy/text_encoders/anima.py`: Qwen·T5 이중 토크나이즈 및 텍스트 인코더 묶음
- `comfy/text_encoders/llama.py`: Qwen3 텍스트 인코더 구현
- `comfy/model_base.py`: 조건 준비 및 velocity → `x0` 변환
- 외부 웨이트 출처: [comfyui_weights_ref.md](../../docs/reference/engines/comfyui_weights_ref.md) (`Anima` 섹션)
