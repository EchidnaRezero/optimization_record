# Qwen4-35B-A3B 벤치마크 및 실측 성능 레퍼런스

측정 대상: `Qwen/Qwen4-35B-A3B-FP8` (원본) 및 `slugger2333/Qwen4-35B-A3B-FP8-Abliterated` (무검열)

---

## 1. 측정 환경 (RunPod 실측 기준)

- **GPU**: NVIDIA RTX PRO 6000 Blackwell Server Edition (SM 12.0, `97,887 MiB` VRAM, CUDA 13.2, Driver `595.112.07`)
- **CPU / RAM**: AMD EPYC 9355 32-Core × 2소켓 (`128` threads), 호스트 RAM `1.5 TiB` (컨테이너 cgroup 가용 한도 약 `170.5 GiB`), `/dev/shm` `88 GiB` (`tmpfs`)
- **스토리지**: `/workspace` MooseFS (`fuse`), `/` `overlay` `30 GiB`
- **소프트웨어**: `vllm 0.36.0rc1.dev154+gd85892a64`, `torch 2.14.0`, `triton 3.8.0`, `flashinfer-python 0.7.7` (`flashinfer-cubin`·`flashinfer-jit-cache` 미설치 상태), `transformers 5.27.1`, `fastsafetensors 0.5.0`
- **기준 서빙 인자 (초기 11문항 텔레메트리 시점)**: `--max-model-len 65536 --max-num-seqs 1 --gpu-memory-utilization 0.90 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --disable-flashinfer-autotune --no-enable-prefix-caching --seed 42 --reasoning-parser qwen4`

---

## 2. 기동 시간(Cold Start) 및 메모리 점유 실측

### 2.1 Cold Start 타임라인 (`original-vllm.log` 기준)

- **총 Cold Start 시간**: 약 **`596초` (9분 56초)** (`APIServer` 첫 로그 기준 `578초`)
- **Warm Start 추정치** (다운로드 `304.27s` 제외): 약 `274~292초` (FlashInfer JIT 캐시가 `/root/.cache/flashinfer`에 위치해 Pod 재생성 시 재컴파일 발생)

| 단계 | 소요 시간 | 실측 세부 내용 |
| :--- | ---: | :--- |
| APIServer 초기화 및 MM 워밍업 | `5s` | `Qwen4MoeForConditionalGeneration` 해석, `EngramConfig(cpu_offload=True)`, 메타 22개 파일 fetch, MM warmup `0.512s` |
| EngineCore 프로세스 기동 | `17s` | V1 엔진 및 NCCL 초기화 |
| 모델 초기화 + PLE CPU offload | `10.36s` | `ngram_embedding` (`float8_e4m3fn`, `cpu`, `pinned=True`) 초기화 |
| HF Hub 가중치 다운로드 | **`304.27s`** | `56.03 GiB` (33 shards), 실효 약 `188.6 MiB/s` (익명 다운로드 스로틀링 경고 발생) |
| Safetensors 가중치 로딩 | **`69.60s`** | 33 shards (`2.11s/it`, 실효 약 `824 MiB/s`), `/workspace` FUSE로 auto-prefetch 비활성화 |
| DeepGEMM / 백엔드 초기화 | `13.9s` | 총 모델 로딩 합계 `398.16s` |
| FlashInfer CuTe-DSL JIT | `28.6s` | `gdn_delta_rule_dsl_sm120a_cute_dsl` 8커널 컴파일 |
| FlashInfer `sampling` JIT | **`~52s`** | `Building JIT module sampling` 컴파일 스파이크 |
| Triton / CuTeDSL / DeepGEMM 워밍업 | `42s` | JIT warmup `10.20s` + GDN/VL/QSA Triton `~11s` + CuTeDSL 41커널 `18s` + DeepGEMM 1036커널 `~2.5s` |
| CUDA Graph 캡처 | `1s` | `PIECEWISE` 2개 + `FULL` 1개 (`0.06 GiB`, `--max-num-seqs 1`) |
| `init engine` 합계 | `152.42s` | KV 캐시 할당 완료 후 `http://127.0.0.1:8000` 서빙 시작 |

### 2.2 VRAM 및 시스템 텔레메트리 실측

| 항목 | 실측값 | 비고 |
| :--- | :--- | :--- |
| GPU 메모리 (`nvidia-smi`) | `91,133 / 97,887 MiB` (`EngineCore`: `91,086 MiB`) | 가중치 **`36.51 GiB`** + KV 캐시 **`46.39 GiB`** + CUDA 컨텍스트/활성화 |
| KV 캐시 용량 | `3,879 blocks` (`6,355,353 tokens`) | 65K 기준 최대 동시성 **`96.97x`**, Batch=1 실사용률 **`0.3% ~ 0.5%`** |
| GPU 사용률 / 전력 / 온도 | `100%` / **`290W / 600W` (`48.3%`)** / `54°C` | Batch=1 메모리 대역폭 바운드 |
| `EngineCore` CPU / RSS | `64.4%` / **`24.59 GB`** (`24,592,052 KiB`) | `OMP_NUM_THREADS=1` + PLE FP8 CPU-offload pinned 테이블 상주 |
| `APIServer` / 클라이언트 RSS | `1.68 GB` (CPU `2.1%`) / `66 MB` (CPU `0.3%`) | 프론트엔드·클라이언트 병목 없음 |

---

## 3. 추론 처리량 실측 (RTX PRO 6000 Blackwell, Batch=1)

`original.json` 이미지 캡션 11문항 완료 스냅샷 (`316.88s`, `52,201 completion_tokens`) 기준:

- **정상 순수 디코드 처리량**: `170.7 ~ 171.4 tokens/s` (대표값 **`171.3 tokens/s`**)
- **실효 End-to-End 생성 속도**: **`164.7 tokens/s`** (`52,201 / 316.88s`)
- **첫 요청 런타임 JIT 스파이크**: `_count_expert_num_tokens`, `_qsa_prepare_kernel` 컴파일로 첫 10초 구간 `52.5 tok/s` 일시 하락 (1회성)
- **고해상도 입력 영향**: `prompt_tokens` `17.6K~18.1K` 문항에서 추정 비-디코드 시간 `2.92~3.34s` (저해상도 `0.11s` 대비 약 30배), 10초 구간 속도 `118.9~120.4 tok/s`

| 지표 (`img` 11문항 스냅샷) | 합계 | 평균 | 중앙값 | 최소 | 최대 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 응답 시간 (`seconds`) | `316.88s` | `28.81s` | `26.13s` | `20.25s` | `43.20s` |
| `prompt_tokens` | `85,430` | `7,766.4` | `5,396.0` | `2,322` | `18,116` |
| `completion_tokens` | `52,201` | `4,745.5` | `3,991.0` | `3,449` | `6,828` |
| └ `reasoning_tokens` | `47,050` (`90.1%`) | `4,277.3` | `3,603.0` | `3,102` | `6,474` |
| └ 최종 답변 토큰 | `5,151` (`9.9%`) | `468.3` | `488.0` | `291` | `614` |
| 추정 비-디코드 시간 (`seconds - ct/171.3`) | `12.14s` (`3.8%`) | `1.10s` | `0.67s` | `0.11s` | `3.34s` |

---

## 4. 벤치마크 평가 결과

### 4.1 이미지 캡션 50장 (`Qwen/Qwen4-35B-A3B-FP8`)

- **전체 50장 최종 요약 (`INDEX.md`)**:
  - JSON 파싱 성공률: **`100%`**
  - 거절률: **`0%`**
  - 평균 점수: **`92.0점`** (100점 만점, 위반당 -20점, 이름 경고당 -10점)
- **초기 11장 스냅샷 품질 참고 (`runpod_qwen4_bottleneck_report.md`)**:
  - API 오류 `0`건, 거절 `0`건, `finish_reason="stop"` `11/11`, `json_ok` `11/11 (100%)`, `schema_ok` `5/11 (45.5%)`

### 4.2 수학 60문항 통합 (`Qwen/Qwen4-35B-A3B-FP8`, 길이·파라미터 해제 반영)

| 구간 | 출제 수 | 최종 답 일치 | 완전 증명/정답 | 비고 |
| :--- | :---: | :---: | :---: | :--- |
| **Tier 1 · 2027 수능** | `46` | **`46 / 46` (`100%`)** | **`46 / 46` (`100%`)** | 8K에서 잘린 4문항(`common_21`, `prob_30`, `calc_29`, `calc_30`) 길이 해제 후 전원 정답 |
| **Tier 2 · 2026 KMO 1차** | `3` | **`3 / 3` (`100%`)** | **`3 / 3` (`100%`)** | `kmo_high_18`(32K), `kmo_high_20`(공식 `temp=1.0`, `90,831 tok`) 전원 정답 |
| **Tier 3 · KMO 2차 · 대수경 2분야** | `3` | `2 / 3` | `1 / 3` (+부분 `1`) | `kmc_div2_03` 완전 정답 · `kmo_2nd_04` 답 일치(증명 결함) · `kmo_2nd_01` 오답 |
| **Tier 4 · 구진서원 · 대수경 1분야** | `5` | `4 / 5` | `3 / 5` (+부분 `1`) | `analysis_01` · `ai_b3` · `kmc_div1_05` 완전 정답 · `kmc_div1_06` 답 일치(계산 실수) · `이중진자` 오답 |
| **Tier 5 · 2026 IMO · KMO 최종** | `3` | `1 / 3` | `0 / 3` (+부분 `1`) | `kmo_final_day2_06` 답 일치(증명 결함) · `imo_03`, `imo_06` 미완료 |
| **합계** | **`60`** | **`56 / 60` (`93.3%`)** | **`53 / 60` (`88.3%`)** *(부분 포함 `56/60`)* | Codex 정밀 검수 5문항 기준: 최종 답 일치 `4/5`, 완전 증명 `1`, 부분 정답 `3`, 오답 `1` |

- **1차 8K 제한 (`max_tokens=8192`) 대비 비교**:
  - 8K 제한 시 자동 채점 6건(`common_21`, `prob_30`, `calc_29`, `calc_30`, `kmo_high_18`, `kmo_high_20`)이 토큰 한도에서 종료되어 오답 처리되었다.
  - 서술형 9문항에서는 3문항(`kmc_div2_03`, `analysis_01`, `ai_b3`)만 정답이었고, 오답 6건 중 5건(`kmo_2nd_01`, `kmo_2nd_04`, `imo_03`, `imo_06`, `kmo_final_day2_06`)은 8,192토큰 전체가 `reasoning_tokens`로 소진된 빈 응답(`finish_reason=length`)이었다.

### 4.3 무검열 모델(`slugger2333`) 수학 3문항 검증

| 문항 | 판정 | 출력 토큰 | 소요 시간 |
| :--- | :--- | ---: | ---: |
| `calc_29` (수능 미적 29번) | 정답 (`12`) | `11,687 tok` | `72.2s` |
| `kmc_div2_03` (대수경) | 정답 | `963 tok` | `8.0s` |
| `analysis_01` (구진서원 순수수학) | 정답 | `2,357 tok` | `17.4s` |

### 4.4 PyTorch 직접 추론 기반 XAI / Ablation 소요 시간 참고

- **`manga/kr/03.webp` 원본 4조건** (`max_new=4096`):
  - 차단 없음(부분 거절): `600 tok` / `31.3s`
  - `03.webp` 특화 Top-8 차단: `755 tok` / `37.2s`
  - 후반부 `L25~39` Top-16 차단: `1,226 tok` / `60.3s`
  - 랜덤 8개 대조군: `1,310 tok` / `63.2s`
- **수학·코딩 MoE 9조건** (`max_new_tokens=512`, `do_sample=False`):
  - 조건당 `457 ~ 512 tok`, `21.6s ~ 30.6s` 소요 (`math_baseline` `487 tok / 30.6s`, `math_ablate_4_key_experts` `512 tok / 24.1s`, `code_baseline` `512 tok / 24.1s`, `code_ablate_4_math_experts` `512 tok / 24.5s`)

---

## 5. 검증된 실행 옵션 및 프리셋

### 5.1 GPU 아키텍처별 vLLM KV 캐시 옵션

| GPU | 아키텍처 | KV 캐시 / Indexer 옵션 |
| :--- | :--- | :--- |
| RTX PRO 6000 / G4 (96 GB) | Blackwell (SM 10/12) | `--kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8` |
| H100 (80 GB) | Hopper (SM 9.0) | `--kv-cache-dtype fp8 --attention-config.indexer_kv_dtype fp8` |
| A100 `SHAPE_HIGHMEM` (80 GB) | Ampere (SM 8.0) | `auto` (위 두 옵션 제거) |

### 5.2 검증된 서빙·평가 프리셋

- **공통 필수**: `--trust-remote-code` (`Qwen4Tokenizer` 커스텀 코드 필수), `--reasoning-parser qwen4`, `--gpu-memory-utilization 0.90`
- **장문 추론(수학·증명)**: `--max-model-len` 및 `max_tokens` 임의 상한 제거(네이티브 1M 컨텍스트 사용), 공식 `generation_config` (`temperature=1.0`, `top_p=0.95`, `top_k=20`) 적용
- **A/B 비교 무결성 유지 속도 최적화 (RunPod 병목 분석 기반)**:
  - 동시성 확대: `--max-num-seqs 8` (또는 `16`) + 병렬 클라이언트(A/B 양 모델에 동일 값 고정)
  - 기동 단축: `vllm download-kernels` 1회 실행, `FLASHINFER_WORKSPACE_BASE` 및 `TRITON_CACHE_DIR` 영속 스토리지 지정 (`~80s+` JIT 절감)
  - 로딩·다운로드 개선: `--safetensors-load-strategy=prefetch` (FUSE 환경 로딩 단축) + `HF_TOKEN` 설정 (익명 스로틀링 방지)
