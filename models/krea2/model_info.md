# Krea 2 — Model Info

- **아키텍처 계열**: Single-stream DiT (`Comfy-Org/Krea-2`, Raw / Turbo, 블록 28개, 폭 6144, 약 12.8B)
- **주의할 아키텍처 특성**:
  - `supported_inference_dtypes = [torch.bfloat16, torch.float16, torch.float32]` 선언으로 인해 ComfyUI `--fast fp16_accumulation` 사용 시 `PRIORITIZE_FP16=True`가 `compute_dtype`을 BF16 → FP16으로 묵시적 전환함.
  - Massive Activations(`~1,920`) 특성으로 FP16 누적 시 고주파 노이즈·구조 환각이 발생하므로 반드시 BF16 compute 유지 필요.
  - 전역 `--use-sage-attention`은 `TextFusionTransformer` 미우회 + `smooth_k=False` 하드코딩으로 검은 화면 붕괴 유발 ([issues.md](issues.md)).

## 전체 흐름 및 구조

```text
프롬프트 ──(chat 템플릿)──► Qwen3-VL-4B 언어 모델 (36층, 폭 2560, 단방향)
  → 3층 간격 12개 층 hidden 스택 (system 접두부 제거)  [B, T, 12, 2560]
┌ DiT ────────────────────────────────────────────────────────────────┐
│ 텍스트: txtfusion (12층 혼합 → 토큰 간 정제) → MLP  → [B, T, 6144]  │
│ 이미지: latent 2×2 패치 선형 사상                   → [B, N, 6144]  │
│ 시간:   σ → 임베딩 → MLP → 공유 tvec (블록별 bias)                  │
│ [텍스트 | 이미지] → 블록 28개 → 마지막 변조·선형 층 → velocity v    │
└─────────────────────────────────────────────────────────────────────┘
  → x0 = x_σ − σ·v → Qwen-Image VAE 디코드 (16채널, 공간 8배 축소) → 이미지
```

- **블록 내부**: pre-norm 잔차 구조 (`RMSNorm → AdaLN → GQA 어텐션(Q 48헤드, K/V 12헤드, QK-norm, 3축 RoPE, 출력 게이트 sigmoid(Wg·h)) → SwiGLU MLP`).
- **토큰 시퀀스**: `[텍스트 T개 | 이미지 N개]` 단일 양방향 시퀀스. 이미지 토큰은 2×2 패치 행 우선 전개, 텍스트 토큰은 3축 RoPE 좌표 `(0, 0, 0)`(회전 없음). 패딩 토큰 없음(템플릿 꼬리 5토큰 포함).
- **출력 & VAE**: flow velocity `v` 예측 (`x0 = x_σ − σ·v`, `σ ∈ [0, 1]`). Qwen-Image VAE (16채널, 8× 공간 축소).

## ComfyUI 주요 코드 경로

기준 커밋: `da8bd08e48deee74d9f6c3bc00aed365b00ec209`

- `comfy/ldm/krea2/model.py`: DiT 본체 (`txtfusion`, 28개 블록, RoPE 위치 부여, 시퀀스 연결·출력 복원)
- `comfy/text_encoders/krea2.py`: 텍스트 인코더 설정 (템플릿, 12개 추출 층, 접두부 제거)
- `comfy/text_encoders/llama.py`: Qwen3 언어 모델 본체
- `comfy/text_encoders/qwen3vl.py`: Qwen3-VL 텍스트 인코더 및 토크나이저 연결
- 외부 웨이트 출처: [comfyui_weights_ref.md](../../docs/reference/engines/comfyui_weights_ref.md) (`Krea2` 섹션)
