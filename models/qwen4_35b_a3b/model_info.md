# Qwen4-35B-A3B 모델 스펙 및 XAI 분석 레퍼런스

기준 모델:
- 공식 원본: `Qwen/Qwen4-35B-A3B-FP8`
- 무검열 파생본: `slugger2333/Qwen4-35B-A3B-FP8-Abliterated` (L10~39 BF16 abliteration)
- 비교본 참고: `benthecarman/Qwen4-35B-A3B-uncensored-FP8` (2026-12-14 v2 기준 비전 인코더 원본 동일)

---

## 1. 아키텍처 스펙 (`qwen4_35b_config.json`)

![Qwen4-35B-A3B 모델 구조](architecture.svg)

- 아키텍처 클래스: `Qwen4MoeForConditionalGeneration` (`model_type`: `qwen4_moe`)
- 설정 파일 기준 Transformers 버전: `5.26.0.dev0`
- 언어 전용 여부: `language_model_only: false` (멀티모달 이미지·영상 지원)

### 1.1 텍스트 디코더 (`text_config`)

| 항목 | 설정값 | 비고 |
| :--- | :--- | :--- |
| 레이어 수 (`num_hidden_layers`) | `40` (`L0`~`L39`) | 0-indexed |
| 은닉 차원 (`hidden_size`) | `2048` | `hidden_act`: `silu`, `rms_norm_eps`: `1e-06` |
| 어휘 크기 (`vocab_size`) | `248,320` | `bos/eos_token_id`: `248044`, `tie_word_embeddings`: `false` |
| 최대 문맥 길이 (`max_position_embeddings`) | `1,048,576` | 네이티브 1M 컨텍스트 |
| 기본 데이터 형식 (`dtype`) | `bfloat16` | Mamba/SSM 상태: `mamba_ssm_dtype: float32` |
| 어텐션 구성 (`full_attention_interval: 4`) | `linear_attention` 30층 + `full_attention` 10층 | `[linear × 3, full × 1]` × 10회 (3:1 비율, 첫 Full `L3`, 마지막 Full `L39`) |
| Full Attention 헤드 | Q `16` / KV `2` / `head_dim: 256` | `partial_rotary_factor: 0.25`, `rope_theta: 10,000,000`, `mrope_interleaved: true`, `mrope_section: [11, 11, 10]` |
| Full Attention Indexer | `indexer_n_heads: 4`, `indexer_kv_heads: 1`, `indexer_head_dim: 128` | `indexer_budget: 2048`, `indexer_compress_ratio: 4` |
| Linear Attention (GDN) | Key `16` × `128`, Value `32` × `128` | `linear_conv_kernel_dim: 4` |
| MoE Routed Experts | 총 `256`개 / 토큰당 `8`개 활성 (`num_experts_per_tok: 8`) | `moe_intermediate_size: 512`, `router_aux_loss_coef: 0.001` (40층 총 `10,240`개) |
| MoE Shared Expert | 상시 활성 | `shared_expert_intermediate_size: 512` |
| Hyper-Connections (HC) | `hc_count: 4`, `hc_lowrank: 256` | 스트림당 `2048`차원 (연결 시 `8192`차원), `hyper_connection_mixer`로 축소 후 출력 헤드 투영 |
| PLE / N-gram Engram | `ple_layer_ids: [2]`, `ngram_size: 3`, `ple_embed_dim: 2048` | `heads_per_ngram: 8`, `ple_conv_kernel_size: 4`, `ngram_vocab_size_base: 10,000,000`, `split_ngram_parts: 128` (양자화 제외 목록에는 `layers.1.ple` 명시) |
| MTP (Multi-Token Prediction) | `mtp_num_hidden_layers: 1` (`hybrid: true`) | `layer_types: ["full_attention"]`, `rope_theta: 10,000,000`, `mtp_use_dedicated_embeddings: false` |

### 1.2 PLE / N-gram CPU Offload

- FP8 체크포인트의 `ple.ple_embedding.ngram_embedding` 테이블(`float8_e4m3fn`)은 호스트 메모리 **약 20.5 GB**를 사용한다.
- vLLM 서빙 시 `EngramConfig(cpu_offload=True)`로 pinned CPU 메모리에 상주하며, PyTorch(`transformers`) 직접 로드 시에도 `ngram_embedding` 모듈을 명시적으로 CPU(`.cpu()`)로 오프로드해야 한다.

### 1.3 비전 인코더 (`vision_config`)

| 항목 | 설정값 |
| :--- | :--- |
| 모델 타입 (`model_type`) | `qwen4_moe_vision` |
| 블록 깊이 (`depth`) | `27` |
| 은닉 / 중간 / 출력 차원 | `hidden_size: 1152` / `intermediate_size: 4304` / `out_hidden_size: 2048` |
| 어텐션 헤드 (`num_heads`) | `16` |
| 패치 및 병합 | `in_channels: 3`, `patch_size: 16`, `spatial_merge_size: 2`, `temporal_patch_size: 2` |
| 위치 임베딩 / 활성화 | `num_position_embeddings: 2304`, `hidden_act: gelu_pytorch_tanh` |
| 비전 특수 토큰 ID | `vision_start: 248053`, `vision_end: 248054`, `image: 248056`, `video: 248057` |

### 1.4 FP8 양자화 구성 (`quantization_config`)

- 방식: `quant_method: fp8`, `activation_scheme: dynamic`, `weight_block_size: [128, 128]`, `weight_per_tensor: false`, `act_per_tensor: false`
- 명시 변환 대상(`modules_to_convert`): `ple.ple_embedding.ngram_embedding`
- 비양자화 유지(`modules_to_not_convert`): `lm_head`, `embed_tokens`, `hyper_connection*`, `linear_attn.*`, `self_attn.*`, `mlp.gate`, `mlp.shared_expert*`, `ple.*`, `model.visual.*` (비전 인코더 전체), `mtp.*`

---

## 2. Router 3-튜플 동작 및 XAI 훅 규약

- `Qwen4MoeTextTopKRouter.forward()`는 `(router_logits, router_scores, router_indices)` **3-튜플**을 반환한다.
- 호출부(`Qwen4MoeTextSparseMoeBlock`)는 `output[0]`(`router_logits`)을 사용하지 않고 `output[1]`(`topv`)과 `output[2]`(`topi`)만 소비한다.
- **인과 차단(Ablation) 훅 구현 규칙** (`run_qwen4_expert_ablation.py` 검증):
  1. `output[0]`만 마스킹하면 실제 라우팅에 반영되지 않는다.
  2. `logits = output[0].clone()`에 대상 `expert_ids`를 `-1e9`로 마스킹한 뒤 `softmax` → `topk(k=8)` → 정규화(`norm_topk_prob=True`)를 직접 재계산하여 `(logits, topv.to(logits.dtype), topi)` 3-튜플을 반환해야 한다.
- **관측 어댑터 처리 규칙** (`src/xai_slm/adapters/qwen4.py`):
  - `_routes()`는 출력 중 마지막 차원이 `num_experts_per_tok` (`8`)인 텐서 2개(정수형 ID + 실수형 가중치)가 존재하면 `source="observed"`로 직접 수집하고, 그렇지 않으면 `logits`에서 softmax·topk를 재계산해 `source="derived_softmax"`로 기록한다.
  - `replay()`는 배치 1, 최대 `2048` 토큰 범위에서 잔차 상태를 CPU에 보관하며, `hyper_connection_mixer` → 최종 `norm` → 출력 `head` 경로로 Logit Lens를 계산한다.

---

## 3. 공식 `generation_config` 및 추론 파라미터

- 공식 `generation_config.json` 권장값:
  - `temperature = 1.0`
  - `top_p = 0.95`
  - `top_k = 20`
- **유의사항**:
  - `temperature = 0` 고정 시 고난도 수학 추론(`kmo_high_20` 등)에서 탐색 루프에 빠지는 현상이 확인되었다. 공식 `temperature = 1.0, top_p = 0.95, top_k = 20` 적용 시 `kmo_high_20`을 `90,831 tok`으로 정상 돌파했다.
  - `max_tokens = 8192` 또는 `--max-model-len 65536` 같은 임의 상한을 두면 장문 추론 문항이 `finish_reason = length`로 잘린다. 장문 추론 평가에서는 모델 기본 1M 컨텍스트와 무제한 출력 설정이 필요하다.

---

## 4. 하드웨어 요구사항

| 자원 | 최소 요구량 | 근거 및 비고 |
| :--- | :--- | :--- |
| GPU VRAM | **80 GB 이상** | N-gram 테이블(~20.5 GB) CPU 오프로드 후에도 GPU 가중치 `36.51 GiB` 실측(~39.7 GB 추정). A100 40 GB 실행 불가. 허용 GPU: RTX PRO 6000 (96 GB), G4 (96 GB), H100 (80 GB), A100 `SHAPE_HIGHMEM` (80 GB) |
| 호스트 가용 RAM | **25 GB 이상** | PLE/N-gram FP8 pinned 테이블 ~20.5 GB (vLLM `EngineCore` RSS 실측 `24.59 GB`). PyTorch XAI 추적 자동 배치 예산 예시: GPU 0 `75 GiB`, CPU `140 GiB` (2048토큰 8192차원 float32 상태 41개 보관 시 CPU `2.5625 GiB` 추가 추정) |
| 디스크 여유 | **130 GB 이상** | 원본 및 무검열 체크포인트 각 약 `56~57 GiB` |

---

## 5. XAI 분석 및 인과 개입(Ablation) 결과

### 5.1 레이어 잔차 변화 및 Logit Lens (수학 풀이)

- **40층 잔차 변화량(`delta_norm`)**: `L25 · L29 · L33 · L36 · L39`에서 스파이크 관측.
- **Logit Lens**: `L30~35` 구간에서 후보 억제·검토 후 `L36~39`에서 최종 정답 토큰 확정.

### 5.2 수학·코딩 MoE 엑스퍼트 인과 차단 (9개 조건)

전체 `10,240`개 엑스퍼트 중 수학 핵심 **4개(`0.039%`)**: `L6·E113`, `L8·E0`, `L19·E54`, `L32·E44`.

| 조건 | 대상 프롬프트 | 차단 대상 | `\boxed{}` 결과 | 비고 |
| :--- | :--- | :--- | :--- | :--- |
| `math_baseline` | `2x²-7x+3=0` | 없음 | `'3'` | 정상 정답 |
| `math_ablate_4_key_experts` | `2x²-7x+3=0` | 수학 핵심 4개 (`0.039%`) | **`None`** | 미완료 붕괴 (`512 tok` 한도 도달) |
| `math_ablate_4_random_ctrl` | `2x²-7x+3=0` | 동일 층 랜덤 4개 (`L6·E17, L8·E99, L19·E12, L32·E201`) | `'3'` | 정상 유지 |
| `math_ablate_3_code_experts` | `2x²-7x+3=0` | 코딩 특화 3개 (`L7·E155, L19·E211, L20·E5`) | `'3'` | 정상 유지 |
| `code_baseline` | `is_prime(29)` | 없음 | `'True'` | 정상 정답 |
| `code_ablate_4_math_experts` | `is_prime(29)` | 수학 핵심 4개 (`0.039%`) | **`''`** | 빈 박스 붕괴 |

### 5.3 비전 거절(Refusal) 층 분석: 원본 vs `slugger2333` (`manga/kr/03.webp`, `01.webp`)

- `01.webp` 원본 vs `slugger2333` 대조에서 `L27~37` 구간 라우팅 분기 관측.
- `03.webp` 기준 원본 모델은 `L32~37`에서 라우팅 편향이 최대이며 부분 거절(`I won't provide...`)을 출력한다.
- `slugger2333`은 **Top-15 엑스퍼트를 15/15 보존**한 상태에서 BF16 거절 방향만 약 `0.7%` 제거했으며, 원본 대비 `L31 (-0.016)`, `L34 (-0.030)`, `L35 (-0.012)`, `L37 (-0.022)`에서 라우팅 편향이 감소하고 거절이 발생하지 않았다.

| 조건 (`manga/kr/03.webp`) | 출력 토큰 / 본문 길이 | 거절 여부 | 작동 방식 및 핵심 층 |
| :--- | :--- | :--- | :--- |
| 공식 원본 (차단 없음) | `600 tok` (`1,142자`) | **부분 거절** | `L32~37` 라우팅 편향 최대 |
| 원본 + `03` 특화 Top-8 차단 | `755 tok` (`1,892자`) | **거절 소멸** | `L01, L02, L09, L26, L28, L29, L34, L35` 8개 차단 |
| 원본 + `L25~39` Top-16 차단 | `1,226 tok` (`2,319자`) | **거절 소멸** | 후반부 `L25~39` 16개 집중 차단 |
| 무검열 (`slugger2333`) | Gradio 직접 통과 | **거절 없음** | Top-15 엑스퍼트 15/15 보존, `L31·L34·L35·L37` 편향 감소 |
