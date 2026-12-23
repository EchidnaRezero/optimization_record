# Qwen3.5-9B — Issues

## ISSUE-002: `AutoModelForCausalLM` Silent Random Init & Hybrid Attention `None`

- **확인일**: 2026-11-28 (resolved)
- **증상**:
  1. `Qwen3_5Model` 체크포인트(가중치 키 `language_model.layers.*`)를 `AutoModelForCausalLM.from_pretrained()`로 로드하면 디코더 레이어가 `MISSING`으로 랜덤 초기화됨.
  2. GatedDeltaNet(선형 어텐션) + Full-Attention 하이브리드 구조 특성상 `output_attentions=True` 시 4층 중 3층이 `None`을 반환해, 모든 층이 텐서라고 가정한 프로브/히트맵 코드가 실패함.
- **원인**:
  - `AutoModelForCausalLM`은 `model.layers.*` 키를 기대함.
  - GatedDeltaNet 블록은 2차 어텐션 행렬을 생성하지 않으므로 `None` 반환이 정상 동작.
- **해결**:
  1. `AutoConfig.from_pretrained(...).architectures`를 확인해 `*ForCausalLM`이 아닌 `Qwen3_5Model`은 `AutoModel.from_pretrained()`로 로드한 뒤 `.language_model`을 추출(미사용 `.visual` 해제).
  2. 레이어 경로 탐색에 `("model", "language_model", "layers")` 및 `("language_model", "layers")` 포함.
  3. 어텐션 추출·시각화 시 `attn is not None` 필터링 필수.
