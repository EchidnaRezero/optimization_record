# vLLM — Runtime Guide & Bottleneck Map

> 관련 기법 풀: [techniques/catalog.json](../../techniques/catalog.json) · 주요 벤치마크 템플릿: [llm_caption_json](../../bench_templates/text/llm_caption_json/benchmark.json) · [llm_math26](../../bench_templates/text/llm_math26/benchmark.json)

## 0. `D1~D6` 구조 · 병목 · 커스텀 포인트

| 깊이 | vLLM 내부 모듈 / 옵션 | 주요 병목 · 커스텀 포인트 |
| --- | --- | --- |
| **`D1`** | SM 세대(SM120/90/80), 80~96GB VRAM, 호스트 RAM(25GB+) | A100 40GB 실행 불가, PLE 오프로드 시 호스트 RAM 확보 |
| **`D2`** | FlashInfer(CuTe-DSL/sampling JIT), Triton, `safetensors-load-strategy=prefetch`, PLE CPU offload | Cold Start 596초(다운로드 304s + JIT ~120s), FUSE auto-prefetch 꺼짐, 캐시 영속화 필수 |
| **`D3`** | MoE Router(`Qwen4MoeTextTopKRouter`), `ngram_embedding`(PLE), GDN/Mamba 하이브리드 | MoE 라우터 개입 시 3-튜플 재계산 주의, 하이브리드 레이어와 prefix caching 호환성 |
| **`D4`** | `--kv-cache-dtype` (`nvfp4`/`fp8`/`auto`), `--no-enable-prefix-caching`, `generation_config` | SM별 KV 플래그 분기, `temperature=0` 무한 루프, `max_tokens`/`max_model_len` 조기 잘림 |
| **`D5`** | 단일 요청 Prefill → Decode | `Batch=1` 메모리 대역폭 바운드(전력 48%), 첫 요청 Triton JIT 스파이크 |
| **`D6`** | `--max-num-seqs 8+`, 동시 배치 클라이언트, Guided JSON(`response_format`) | 동시성 8 이상으로 처리량 확보, A/B 비교 시 동시성 고정 |

---

## 1. 검증 환경 및 패키지 버전

### 1.1 실측 하드웨어·런타임 (RunPod)

- **GPU**: NVIDIA RTX PRO 6000 Blackwell Server Edition (SM 12.0, VRAM `97,887 MiB`, CUDA `13.2`, Driver `595.112.07`)
- **CPU / RAM**: AMD EPYC 9355 32-Core × 2소켓 (`128` threads), 호스트 RAM `1.5 TiB` (컨테이너 cgroup 가용 한도 약 `170.5 GiB` / `183,020,646,400 bytes`), `/dev/shm` `88 GiB` (`tmpfs`)
- **스토리지**: `/workspace` = MooseFS FUSE, `/` = `overlay` `30 GiB`

### 1.2 최소 하드웨어 요구 사항

- **GPU VRAM**: 최소 `80 GB` 필수 (`Qwen4-35B-A3B-FP8` 모델 가중치 GPU 점유 실측 `36.51 GiB`, 사전 안내 ~`39.7 GB` → A100 40 GB 실행 불가)
  - 허용 GPU: `G4` / RTX PRO 6000 Blackwell (`96 GB`), `H100` (`80 GB`), `A100 SHAPE_HIGHMEM` (`80 GB`)
- **호스트 가용 RAM**: 최소 `25 GB` (`25,000,000,000 bytes`)
  - FP8 PLE(N-gram) 테이블(`ngram_embedding`, `float8_e4m3fn`, `cpu`, `pinned=True`)이 호스트 메모리 약 `20.5 GB` 점유 (`EngineCore` RSS 실측 `24.59 GB`).
  - 기동 전 `/proc/meminfo`의 `MemAvailable`과 컨테이너 cgroup 한도(`memory.max - memory.current` 등) 중 작은 값으로 25 GB 이상인지 확인한다.
- **디스크 여유**: `130 GB` 이상 (원본 `56.03 GiB` / ~`57 GiB`, 무검열 ~`57 GiB` 동시 캐시 기준)

### 1.3 검증된 핵심 패키지 버전 (`original-packages.txt`)

| 분류 | 패키지 | 검증 버전 | 비고 |
| --- | --- | --- | --- |
| 추론 엔진 | `vllm` | `0.36.0rc1.dev154+gd85892a64` | V1 엔진, Qwen4 지원 빌드 |
| 딥러닝 프레임워크 | `torch` | `2.14.0` | `torchvision 0.29.2`, `torchaudio 2.11.1`, `torchcodec 1.0.0` |
| 컴파일러 / 커널 | `triton` | `3.8.0` | `tokenspeed-triton 3.9.10.post20261028` |
| 어텐션 / 샘플링 | `flashinfer-python` | `0.7.7` | 실측 당시 `flashinfer-cubin`, `flashinfer-jit-cache` 미설치 |
| 커널 라이브러리 | `nvidia-cutlass-dsl` | `4.8.0` | `tokenspeed-mla 2.0.3`, `tilelang 0.1.12`, `quack-kernels 0.6.5`, `humming-kernels 0.1.20`, `kernels 0.19.3` |
| 모델 / 토크나이저 | `transformers` | `5.27.1` | `tokenizers 0.23.3`, `huggingface_hub 2.7.0`, `hf-xet 1.8.2` |
| 가중치 로딩 | `safetensors` | `0.9.0rc1` | `fastsafetensors 0.5.0`, `compressed-tensors 0.20.1` |
| CUDA / 통신 | `cuda-toolkit` | `13.0.3.0` | `cuda-python 13.5.1`, `nvidia-nccl-cu13 2.30.7`, `nvidia-cudnn-cu13 9.24.0.43` |
| 구조화 출력 | `xgrammar` | `0.2.9` | `llguidance 1.7.6`, `outlines_core 0.2.14` |
| API / 클라이언트 | `openai` | `3.71.0` | `fastapi 0.136.3`, `uvicorn 0.58.0`, `gradio 6.33.1`, `pillow 13.0.0`, `pip 26.3.1` |

---

## 2. GPU별 KV 캐시 옵션

아키텍처(SM 버전)에 따라 지원하는 KV 캐시 양자화 옵션이 다르다.

| GPU 아키텍처 | 대상 GPU 예시 | KV 캐시 관련 플래그 | 비고 |
| --- | --- | --- | --- |
| **Blackwell (SM 10 / SM 12)** | `G4` (96 GB), RTX PRO 6000 Blackwell | `--kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8` | 기본값. RTX PRO 6000(`--gpu-memory-utilization 0.90`)에서 KV 캐시 `46.39 GiB` (`3,879 blocks`, `6,355,353 tokens`, 65K 기준 최대 동시성 `96.97x`) 할당 |
| **Hopper (SM 9.0)** | `H100` (80 GB) | `--kv-cache-dtype fp8 --attention-config.indexer_kv_dtype fp8` | `nvfp4`를 `fp8`로 변경 |
| **Ampere (SM 8.0)** | `A100 80GB` (`SHAPE_HIGHMEM`) | 플래그 제거 (`auto` 사용) | `--kv-cache-dtype nvfp4` 및 `--attention-config.indexer_kv_dtype fp8` 모두 제거 |

---

## 3. 기동(Cold Start) 병목 및 캐시 영속화

### 3.1 실측 Cold Start 타임라인 (총 `596초`, `APIServer` 첫 로그 기준 `578초`)

| 단계 | 실측 소요 | 로그 근거 및 병목 원인 |
| --- | ---: | --- |
| APIServer 초기화 및 MM 워밍업 | `5s` | `Qwen4MoeForConditionalGeneration`, `tokenizer_mode='qwen4'` (slow tokenizer 경고), MM warmup `0.512s` |
| EngineCore 기동 + 모델 골격/PLE | `27.36s` | `EngineCore` spawn `17s` + 모델 초기화 및 `ngram_embedding` CPU offload `10.36s` |
| HF Hub 가중치 다운로드 | `304.27s` | `56.03 GiB` (33 shards, 실효 ~`188.6 MiB/s`). `HF_TOKEN` 미설정으로 익명 스로틀링 경고 발생 |
| Safetensors 가중치 로딩 | `69.60s` | 33 shards (`2.11s/it`, 실효 ~`824 MiB/s`). `/workspace`가 FUSE로 인식되어 auto-prefetch 비활성화 |
| DeepGEMM/백엔드 초기화 | `13.9s` | 총 모델 로딩 `398.16s`, GPU `36.51 GiB` 점유 |
| FlashInfer CuTe-DSL JIT | `28.6s` | `gdn_delta_rule_dsl_sm120a_cute_dsl` 8커널 컴파일 (`/root/.cache/flashinfer` 저장) |
| FlashInfer `sampling` JIT | `~52s` | `flashinfer-cubin`, `flashinfer-jit-cache` 미설치로 JIT 컴파일 발생 |
| Triton/CuTeDSL/DeepGEMM 워밍업 | `42s` | JIT warmup `10.20s` + GDN/VL/QSA Triton `~11s` + CuTeDSL 41커널 `18s` + DeepGEMM 1036커널 `~2.5s` |
| CUDA Graph 캡처 | `1s` | `PIECEWISE` 2개 + `FULL` 1개 (`0.06 GiB`, `--max-num-seqs 1` 기준) |
| **합계 (`init engine`)** | **`152.42s`** | 다운로드(`304.27s`) 제외 Warm Start 추정치 약 `274~292초` |

- 첫 요청 시 런타임 Triton JIT(`_count_expert_num_tokens`, `_qsa_prepare_kernel`)가 1회 발생해 첫 10초 생성 속도가 `52.5 tok/s`로 일시 하락한다(정상 순수 디코드 처리량 `170.7 ~ 171.4 tok/s`, 대표값 `171.3 tok/s`).

### 3.2 캐시 영속화 및 기동 단축 설정

컨테이너 오버레이(`/root/.cache/...`)에 캐시가 쌓이면 Pod 재생성 시 매번 `~80s+`의 JIT 컴파일이 반복된다. 영구 볼륨(`/workspace`)에 아래 환경 변수를 지정한다.

```bash
export HF_HOME="${HF_HOME:-/workspace/hf_cache}"
export FLASHINFER_WORKSPACE_BASE="${FLASHINFER_WORKSPACE_BASE:-/workspace/.cache/flashinfer}"
export TRITON_CACHE_DIR="${TRITON_CACHE_DIR:-/workspace/.cache/triton}"
export HF_TOKEN="<your_token>"  # 익명 다운로드 스로틀링·차단 방지
```

- **프리컴파일 커널 1회 다운로드**: `DOWNLOAD_KERNELS=1`로 설정하거나 사전에 `vllm download-kernels`를 1회 실행해 FlashInfer `sampling` / CuTe-DSL JIT 스파이크를 제거한다.
- **FUSE 볼륨 로딩 가속**: `/workspace`가 MooseFS FUSE인 경우 기본 auto-prefetch가 꺼지므로 `--safetensors-load-strategy=prefetch`를 명시한다(가용 RAM `93.82 GiB` 이상 환경에서 안전).

---

## 4. 검증된 기동 플래그 및 처리량 튜닝

### 4.1 `start_vllm_runpod.sh` 기준 표준 실행 명령

```bash
# 모델 매핑:
#   original   -> Qwen/Qwen4-35B-A3B-FP8
#   uncensored -> slugger2333/Qwen4-35B-A3B-FP8-Abliterated
#                (Colab 스크립트 기준: benthecarman/Qwen4-35B-A3B-uncensored-FP8)

bash scripts/start_vllm_runpod.sh original|uncensored [serve|batch|chat] [options]
```

스크립트가 실행하는 검증된 vLLM 플래그 구성(Blackwell 기준):

```bash
vllm serve "$model" \
  --host 127.0.0.1 \
  --port 8000 \
  --max-num-seqs "${MAX_NUM_SEQS:-8}" \
  --gpu-memory-utilization 0.90 \
  --trust-remote-code \
  --safetensors-load-strategy="${SAFETENSORS_LOAD_STRATEGY:-prefetch}" \
  --reasoning-parser qwen4 \
  --generation-config vllm \
  --seed 42 \
  --kv-cache-dtype nvfp4 \
  --attention-config.indexer_kv_dtype fp8 \
  --disable-flashinfer-autotune \
  --no-enable-prefix-caching
```

주요 플래그 설명:
- `--trust-remote-code`: `Qwen4Tokenizer` 커스텀 코드 로드에 필수.
- `--max-model-len` **미지정**: 모델 기본 1M 컨텍스트를 사용한다. `--max-model-len 65536`으로 제한하면 고난도 수학 문항에서 조기 잘림(`finish_reason=length`)이 발생한다.
- `--max-num-seqs 8`: 기본값을 `1`에서 `8`로 상향(클라이언트 `--concurrency` 기본값도 `MAX_NUM_SEQS`와 동일하게 연동).
- `--safetensors-load-strategy=prefetch`: FUSE 네트워크 스토리지에서 auto-prefetch 비활성화 우회.
- `--no-enable-prefix-caching`: 공통 system prompt 재계산을 줄이기 위해 제거를 검토할 수 있으나, GDN/Mamba 하이브리드 레이어 환경에서는 1~2문항으로 결정성·안정성을 먼저 검증한 뒤 적용한다.
- **스크립트 안전장치**: `python -m pip list > "runs/$variant-packages.txt"` 자동 기록, `http://127.0.0.1:8000/health` 포트 점유 검사 및 최대 3600초 대기(5초 폴링), `trap cleanup EXIT`로 백그라운드 서버 `SIGTERM` 정리.

### 4.2 클라이언트 처리량 및 추론 파라미터 튜닝

1. **Batch=1 직렬 실행 해소 (`Batch=8` 이상 적용)**:
   - `Batch=1` 실측 시 KV 캐시 사용률 `0.3% ~ 0.5%`, GPU 전력 `290W / 600W` (`48.3%`), 65K 기준 최대 동시성 `96.97x`가 유휴 상태인 메모리 대역폭 바운드가 확인되었다.
   - 서버 `--max-num-seqs 8`(또는 `16`)과 클라이언트 `ThreadPoolExecutor(max_workers=8)`(`--concurrency 8`)를 함께 적용하고 결과는 입력 순번대로 정렬 저장한다.
   - **A/B 비교 무결성**: 비교 대상 두 모델에 동일한 `--max-num-seqs`와 클라이언트 동시성 값을 고정해 부동소수점 배치 편차를 통제한다.
2. **샘플링 및 출력 길이 설정**:
   - 추론 모델(Qwen4 등)은 `generation_config.json` 공식값(`temperature=1.0, top_p=0.95, top_k=20`)을 우선 확인한다. `temperature=0` 고정 시 고난도 수학 문항(`kmo_high_20` 등)에서 무한 탐색 루프가 발생한다.
   - 배치 평가에서 임의의 `max_tokens` 상한(예: `8192`)을 두지 않는다. 실측 `img` 11문항 기준 전체 생성 토큰의 `90.1%`(`47,050 / 52,201`)가 `reasoning_tokens`였으며, `math` 고난도 문항은 8K 상한에서 다수 잘린다.
3. **클라이언트 I/O 경량화**:
   - HTTP Keep-Alive(`requests.Session` 또는 `httpx`)를 사용해 TCP 재연결 오버헤드를 줄인다.
   - 문항 1건이 완료될 때마다 JSONL append 또는 원자적 저장(`.tmp` → replace)으로 중간 결과를 보존한다.
4. **비-A/B 프로덕션 최적화(출력 분포 변경 가능)**:
   - `response_format` JSON Schema(Guided JSON): 실측 `img` 11문항에서 `json_ok`는 `100%`였으나 `schema_ok`는 `5/11 (45.5%)`였다. 프로덕션에서는 구조화 출력 강제로 스키마 위반을 방지한다.
   - 고해상도 이미지 `max_pixels` 상한: `17.6K~18.1K` prompt 토큰 이미지의 비-디코드 시간(`2.92~3.34s`, 저해상도 `0.11s` 대비 약 30배)을 축소할 수 있으나 세부 텍스트 캡션 품질과 트레이드오프가 있다.

---

## 5. 장애 회고(Postmortem)

| # | 발생 구간 | 실수 / 오류 내용 | 피해 | 해결 및 재발 방지 |
| :-: | --- | --- | --- | --- |
| 1 | vLLM 기동 (`original`) | `uv venv`에 `pip` 미포함으로 `python -m pip list` 즉시 실패 + `Qwen4Tokenizer`에 필요한 `--trust-remote-code` 누락 | 재시도 ~2분 | `pip` 설치 및 `start_vllm_runpod.sh`에 `--trust-remote-code` 기본 포함 |
| 2 | 수학 배치 평가 (`batch_eval.py`) | `max_tokens=8192`, `--max-model-len 65536` 제한을 유지해 킬러·KMO·IMO 11문항이 `finish_reason=length`로 잘림 | 32K→65K→1M 3단계 재실행, ~30~40분 (약 \$1.5~2.0) | `max_tokens` 제한 및 `--max-model-len 65536` 삭제(모델 기본 1M 사용) |
| 3 | 수학 추론 파라미터 | `temperature=0` 고정으로 `kmo_high_20` 등이 무한 탐색 루프 진입 | 재실행 ~15분 (약 \$0.7) | `generation_config.json` 공식값(`temperature=1.0, top_p=0.95, top_k=20`) 우선 적용 |
| 4 | Gradio 영상 처리 (`chat_ui.py`) | `compact_video()`에서 `setpts=N/(1*TB) -r 1` 누락으로 vLLM `num_frames=32` 샘플링 편중 + 임의 프레임 상한 반복 제안 | UI 재수정·재기동 다수 | 전체 프레임 대비 비율(`0.01%~100%`) 기반 단일 `ffmpeg` 패스 균등 샘플링 및 HTTP 400 본문 표시 |
| 5 | MoE 엑스퍼트 차단 (`run_qwen4_expert_ablation.py`) | `Qwen4MoeTextTopKRouter.forward()` 3-튜플 `(router_logits, router_scores, router_indices)` 중 호출부가 버리는 `output[0]`만 수정해 차단 미적용 상태로 9조건 실행 | 1차 실행 ~6분 (약 \$0.27) | `masked_logits`로 `softmax` + `topk` + 정규화를 재계산해 `(logits, topv, topi)` 반환 |
| 6 | 만화 차단 실험 (`run_qwen4_vision_xai_ablation.py`) | `max_new_tokens=256`으로 `<think>` 초반만 보고 최종 거절/통과(`eos=True`) 미확인 상태에서 `57 GB` 원본 캐시 삭제 | 재다운로드·재실험 ~6분 (약 \$0.27) | `eos=True` 완전 종료(`max_new=4096`) 확인 후 캐시 정리 |
| 7 | 파이썬 도구 3문항 (`math_with_python.py`) | `MAX_TURNS=12` 도달 시 `tool_choice="none"` 마무리 턴 누락으로 `\boxed{}` 없이 종료 + 중간 저장 누락으로 앞 2문항 유실 | ~13분 (약 \$0.6) | 문항 완료 즉시 디스크 저장 + 마지막 턴 `tool_choice="none"` 최종 답변 강제 |
| 8 | XAI 3-과업 스크립트 (`run_qwen4_multitask_xai.py`) | `list`인 `layers`를 `layers[str(idx)]`로 인덱싱 + `rt.get("mass") or []` numpy 배열 truthiness 에러 | 재실행 ~2.5분 | 원격 업로드 전 로컬 CPU mock 및 문법·타입 검사 선행 |
| 9 | 원격 SSH 프로세스 재기동 | `ssh ... "pkill -f 'scripts/chat_ui.py' && ..."`가 현재 SSH `bash -c` 명령 문자열에 자기 매칭되어 후속 재기동 미실행 | 재기동 2회 추가 | `pkill -f "[s]cripts/chat_ui.py"` 패턴으로 자기 매칭 방지 |
| 10 | 원본 `03.webp` 차단 내부 활성 기록 | 차단 전(`baseline`)만 `trace_image()`로 기록하고 차단 후 상태의 40층 잔차·라우팅 미기록 | 3자 내부 패턴 직접 비교 불가 | 모든 인과 개입(ablation) 실험에서 개입 전·후 내부 활성 + 생성 결과를 쌍으로 기록 |
