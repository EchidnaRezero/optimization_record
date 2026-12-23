# Qwen3.5-9B 모델 기술 사양 (Spec)

## 요약

Qwen3.5-9B는 `XAI_SLM`에서 두 가지 역할로 사용된다.

1. **Frozen Text Encoder (TE)**: MOSS-Image 앞단 텍스트 인코더(`OpenMOSS-Team/MOSS-Image-Base/text_encoder`, `Qwen3_5Model`, 32 layers)와 DiT 입구 `text_embedder.proj` 프로젝터 조합. 어댑터: `MossQwen35Adapter` (`src/xai_slm/adapters/moss_qwen35.py`).
2. **Captioning VLM**: Qwen-VL 계열 비전-언어 모델(Qwen3.5-9B VLM, Qwen2.5-VL, ToriiGate-0.5 공용). 어댑터: `QwenVLMAdapter` (`src/xai_slm/adapters/vlm_qwen.py`).

---

## 1. 아키텍처 · 레이어 경로 · 모델 로딩

### 1.1 텍스트 디코더 및 하이브리드 어텐션 구조
- **체크포인트 / 레이어 수**: `OpenMOSS-Team/MOSS-Image-Base/text_encoder` 기준 `Qwen3_5Model`, 트랜스포머 디코더 32 layers.
- **하이브리드 어텐션**: GatedDeltaNet 선형 어텐션(linear-attention) 블록과 주기적 Full-Attention 블록이 교차 배치된다 (`issues/002_qwen35_model_loading_and_hybrid_attn.md`).
  - `output_attentions=True`로 추론할 때 4개 레이어 중 3개(GatedDeltaNet)는 이차 어텐션 행렬을 생성하지 않고 `None`을 반환한다.
  - 매 4번째 Full-Attention 레이어만 `[B, H, S, S]` 형태의 어텐션 텐서를 반환한다.

### 1.2 체크포인트 로딩 규칙
- **`MossQwen35Adapter.from_pretrained()`** (`src/xai_slm/adapters/moss_qwen35.py:186-230`):
  - 기본 dtype은 `torch.bfloat16`, 기본 device는 `"cuda"`.
  - `AutoConfig.from_pretrained(...).architectures`를 검사해 로딩 클래스를 분기한다 (`ISSUE-002`, commit `2776ba1`):
    - `*ForCausalLM` 아키텍처 포함 시: `AutoModelForCausalLM.from_pretrained(..., dtype=load_dtype)`.
    - 그 외 (`Qwen3_5Model` 등): `AutoModel.from_pretrained(..., dtype=load_dtype)`로 로드한 뒤 `.language_model` 서브모듈만 추출하고, 미사용 비전 가중치를 해제하기 위해 `del full_model.visual`을 수행한다.
  - `projector_path`가 주어지면 `load_moss_text_projector()`로 `text_embedder.proj`만 추가 로드한다.
- **`QwenVLMAdapter.from_pretrained()`** (`src/xai_slm/adapters/vlm_qwen.py:160-186`):
  - `AutoProcessor.from_pretrained()`와 `AutoModelForImageTextToText.from_pretrained(..., torch_dtype=load_dtype)`를 사용한다 (기본 `torch.bfloat16`).
  - `model.config.image_token_id`를 읽어 `vision_token_id`로 설정한다.

### 1.3 내부 모듈 탐색 경로
`MossQwen35Adapter`와 `QwenVLMAdapter`는 체크포인트 중첩 구조 차이를 흡수하기 위해 아래 순서대로 내부 모듈을 탐색한다 (`src/xai_slm/adapters/moss_qwen35.py:34-89`).

| 대상 | 탐색 순서 |
|---|---|
| Decoder layers (`_resolve_layers`) | `model.layers` → `model.language_model.layers` → `language_model.layers` → `language_model.model.layers` → `transformer.h` → `layers` |
| Final norm (`_resolve_final_norm`) | `model.norm` → `model.language_model.norm` → `language_model.norm` → `language_model.model.norm` → `norm` |
| LM Head (`_resolve_lm_head`) | `lm_head` → `embed_out` → `get_output_embeddings()` |

---

## 2. 어댑터 인터페이스 및 기능

두 어댑터 모두 `BaseModelAdapter` (`src/xai_slm/adapters/base.py`)를 상속하며, `torch`와 `PIL`을 런타임 메서드 내부에서 지연 임포트(lazy import)하므로 PyTorch가 없는 CPU 전용 환경에서도 `xai_slm` 패키지 임포트가 가능하다.

### 2.1 `MossQwen35Adapter` (`src/xai_slm/adapters/moss_qwen35.py`)

| 메서드 / 함수 | 역할 | 세부 동작 |
|---|---|---|
| `load_moss_text_projector(checkpoint_path, device, dtype)` | DiT `text_embedder.proj` 단독 로드 | `safetensors.torch.safe_open`으로 `text_embedder.proj.weight`/`bias` (`proj.weight`/`bias` 포함)만 로드하여 10 GB DiT 본체 로드를 생략. 디렉터리 입력 시 `model.safetensors.index.json` → `*.safetensors` → `transformer/*.safetensors` 순으로 탐색. |
| `tokenize_with_spans(text)` | 토큰화 및 문자 오프셋 복원 | `return_offsets_mapping=True` 우선 사용, 미지원 시 `_fallback_spans()`로 근사 문자 범위 복원. `TokenizationResult` 반환. |
| `forward_with_hooks(text, image=None, hook_cfg=None)` | 활성화·어텐션·그래디언트 수집 및 패칭 | 지정 레이어에 forward hook 등록 후 `finally`에서 일괄 해제. `PatchSpec` 기반 특정 `(layer, token_idx)` Activation Patching 지원. `enable_grad_input=True` 시 입력 임베딩에 대해 `torch.autograd.grad`로 Grad×Input 수집. 어텐션 수집 시 `None` 레이어 자동 필터링. |
| `project_to_dit(hidden_states)` | DiT 프로젝터 통과 게인 측정 | 2D/3D hidden state를 `text_embedder.proj`에 통과시키고 `ProjectionResult(projected, input_norms, output_norms, pass_through_gain)` 반환 (`gain = output_norms / max(input_norms, 1e-8)`). |
| `unembed_logits(hidden_state)` | Logit Lens 언임베딩 | `_final_norm` + `_lm_head` 적용 후 float32 numpy 로짓 반환. |
| `decode_token_id(token_id)` | 단일 토큰 ID 디코딩 | `tokenizer.decode` → `convert_ids_to_tokens` → `str(token_id)` 폴백. |

### 2.2 `QwenVLMAdapter` (`src/xai_slm/adapters/vlm_qwen.py`)

| 메서드 / 함수 | 역할 | 세부 동작 |
|---|---|---|
| `mask_image(image, regions, return_pil=None)` / `mask_image_regions()` | Visual Knockout용 이미지 마스킹 | 원본 이미지를 변경하지 않고(non-mutating) `MaskRegion`의 정규화/픽셀 `bbox` 또는 `patch_coords` + `grid_shape` 영역을 `fill_mode` (`"mean"` 또는 `"zero"`)로 채움. |
| `forward_with_hooks(text, image=None, hook_cfg=None)` | 멀티모달 forward 및 훅 수집 | `_prepare_inputs()`로 텍스트·이미지 입력을 준비하고 대상 레이어의 hidden state 및 비-`None` 어텐션 수집. |
| `generate_with_vision_attn(image, prompt, max_new_tokens=32, mask_regions=None, layers=None, head_agg="mean", **generate_kwargs)` | 캡션 생성 + 2D 비전 패치 어텐션 추출 | `model.generate(..., output_attentions=True, output_scores=True, return_dict_in_generate=True)` 실행. 생성 토큰별 softmax 확률(`generated_token_probs`)과 `(gen_len, grid_h, grid_w)` 2D 비전 어텐션 맵(`vision_attn_maps`, 헤드 집계 `mean`/`max`)을 `VisionAttnResult`로 반환. |

---

## 3. DiT 프로젝터 및 후단 MOSS-Image DiT 연동 동작

출처: `docs/pipelines/01_caption_dit_te.md`, `MOSS_LORA_BLOCK_FINDINGS.md`, `experiments/case_studies/runs/20261128_01_stage1_yuina_hbr/REPORT.md`.

### 3.1 Frozen TE → `text_embedder.proj` 구간
- **단방향 문맥화(Causal Contextualization)**: Causal LLM 인코더 특성상 앞선 문맥과 어순에 따라 뒤따르는 단어의 내부 임베딩이 사전지식(Prior) 쪽으로 이동한다. TE를 동결한 채 후단 DiT LoRA만 학습할 경우 이 드리프트를 교정하기 어렵다. 반대로 캐릭터 묘사를 문장 앞단에 두면 후단 배경/장면 텍스트가 바뀌어도 캐릭터 구간 드리프트가 `0.00` (`stability_cos = 1.00000`)으로 유지된다.
- **서브워드 분해 및 프로젝터 감쇠**: 인코더가 의미를 모르는 커스텀 트리거·기호·희소 코드(예: `@mcsto1y`, `@sty1ecg`, `@sscg2a` — 5토큰 분해, 순수 노이즈)는 `text_embedder.proj`에서 감쇠되어 기여도가 소멸하는 반면, TE가 의미를 아는 자연어·구체적 외형 표현은 높은 통과 게인을 유지한다.

### 3.2 후단 MOSS-Image DiT 42블록 기능 분포
프로젝터를 통과한 텍스트 조건은 후단 MOSS-Image DiT(42블록, 블록당 24헤드 × 128차원 = 1,008개 어텐션 헤드)에서 블록 구간별로 역할을 분담한다.

| 블록 구간 | 핵심 역할 |
|---|---|
| `0..7` | 배경·포즈·구도 (캐릭터·체형 토큰 어텐션 거의 0) |
| `8..13` (특히 `8, 10, 11, 13`) | 체형 골격(근육선·복근·골반) + 앞머리/금발 1차 앵커 |
| `14..17` | 공통 구조·배경 (단독 LoRA On/Off 변화 미미) |
| `18..24` (특히 `19..21`) | 캐릭터 이름·체형 중간 바인딩 허브 |
| `25..36` (특히 `25..31, 33`) | 캐릭터 얼굴·눈·앞머리·고유 장식 + 골반 실루엣 완성 주력 대역 |
| `37..41` | 미세 질감·피부톤·색감 마감 |

---

## 4. 알려진 특이사항 및 이슈 (Known Quirks)

### 4.1 Template Sink 편중 (`92.3%`)
- 출처: `docs/pipelines/01_caption_dit_te.md` (선행 `XAI_DiT` `E4-2` 실측).
- MOSS-Image는 텍스트 어텐션의 **`92.3%`**가 Template/Register 토큰에 집중된다 (비교: Anima `8.3%`, Krea 2 `46.1%`).
- 실제 캡션 본문이 통과하는 통로가 극도로 좁아지므로, 어텐션 히트맵만 단독으로 해석하면 템플릿 싱크 토큰이 과대평가될 수 있다.

### 4.2 비정방 `image_grid_thw` 폴백 및 Visual Knockout 마스크 비율 결함 (`ISSUE-001`, 상태: Open)
- 출처: `issues/001_vlm_qwen_non_square_grid_and_mask_ratio.md`.
- **`spatial_merge_size` 미반영 및 `(1, N)` 폴백**:
  - `QwenVLMAdapter._find_vision_indices()` (`src/xai_slm/adapters/vlm_qwen.py:358-364`)는 `inputs["image_grid_thw"][0]`을 `(int(thw[1]), int(thw[2]))`로 그대로 읽으며 `vision_config.spatial_merge_size`(Qwen-VL 기본 `2`)로 나누지 않는다.
  - `_infer_grid_shape()` (`src/xai_slm/adapters/vlm_qwen.py:101-107`)는 완전제곱수(`side * side == num_vision_tokens`)만 2D 정방 그리드로 인식하고, 비정방 이미지(예: 16:9)에서 병합된 토큰 수 `N`이 제곱수가 아닐 경우 `(1, N)` 1D 스트립으로 폴백한다. 이로 인해 2D 공간 어텐션 맵과 `mask_image_regions()`의 패치-픽셀 좌표가 왜곡된다.
- **고정 `top_k_patches=2` 마스크 부족**:
  - `vision_grounding.py`의 기본 `top_k_patches=2`는 1,000+ 패치 고해상도 이미지에서 전체 면적의 약 `0.2%`만 가려 `~99.8%`가 남으므로, 실제로 이미지를 보고 생성한 속성도 `hallucinated`로 오판정될 수 있다.
- **미적용 수정안**: `image_grid_thw // spatial_merge_size`로 `(H, W)` 계산 및 `H * W == len(indices)` 검증 추가, `vision_grounding.py`의 고정 `top_k_patches=2`를 전체 패치 면적 비율(`top-p%`) 기반으로 변경.

### 4.3 `Qwen3_5Model` 로딩 시 Silent Random Init 및 하이브리드 `None` 어텐션 (`ISSUE-002`, 상태: Resolved)
- 출처: `issues/002_qwen35_model_loading_and_hybrid_attn.md` (commit `2776ba1`).
- **원인**: `Qwen3_5Model` 체크포인트(`language_model.layers.*`)를 `AutoModelForCausalLM.from_pretrained()`로 직접 로드하면 키 접두사 불일치(`MISSING`)로 디코더 레이어가 무작위 초기화되는 문제가 있었다. 또한 `_resolve_layers()`에 `language_model.layers` 경로가 빠져 `AttributeError`가 발생했다.
- **해결**: `MossQwen35Adapter.from_pretrained()`가 `AutoConfig.architectures`를 검사해 `AutoModel` 로드 후 `.language_model`을 추출하고 `.visual`을 제거하도록 수정했다. `_resolve_layers()` / `_resolve_final_norm()`에도 중첩 경로를 추가했다.
- **잔여 특성**: 하이브리드 GatedDeltaNet 레이어가 `outputs.attentions`에 `None`을 반환하는 동작은 아키텍처 고유 특성이므로, 어댑터 외부에서 `outputs.attentions`를 직접 참조할 때 `attn_tensor is not None` 필터링이 필요하다.
