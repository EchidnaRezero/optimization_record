# Muse-Glimmer-1.5-30B — Model Info

- **모델 ID**: `meta-models/Muse-Glimmer-1.5-30B`
- **아키텍처 계열**: SLM (30B, Reasoning / Thinking 지원)
- **최대 컨텍스트**: `131,072` (128K)
- **검증 정밀도 · 엔진**: `BF16` / `vLLM 0.36.0rc1.dev479+g25da15496` (Colab G4 / RTX PRO 6000 Blackwell 96GB, 2026-12-21)

## 외부 웨이트 출처 (2026-12-21 HF 확인)

| 구분 | Hugging Face 리포지토리 | 형식 | 상태 |
| --- | --- | --- | --- |
| 원본 (BF16) | `meta-models/Muse-Glimmer-1.5-30B` | BF16 · 12 safetensors (~60 GB GPU) | `analyzed` (G4) |
| NVFP4 후보 | `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | NVFP4 · 5 safetensors | `unverified_ref` |
| GGUF 후보 | `meta-models/Muse-Glimmer-1.5-30B-GGUF`, `unsloth/Muse-Glimmer-1.5-30B-GGUF` | GGUF (`llama.cpp` 폴백) | `unverified_ref` |
| 무검열 후보 | `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` | BF16 · 13 safetensors | `unverified_ref` |
