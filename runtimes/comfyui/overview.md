# ComfyUI — Runtime Guide & Bottleneck Map

> 모델별 공식 웨이트 출처: [weights_ref.md](weights_ref.md) · 커스텀 노드: [nodes_ref.md](nodes_ref.md) · 샘플 프롬프트: [prompts_ref.md](prompts_ref.md)
> 관련 기법 풀: [techniques/catalog.json](../../techniques/catalog.json) · 주요 벤치마크 템플릿: [t2i_default](../../bench_templates/image/t2i_default/benchmark.json)

## 1. `D1~D6` 구조 · 병목 · 커스텀 포인트

| 깊이 | ComfyUI 내부 모듈 / 옵션 | 주요 병목 · 커스텀 포인트 |
| --- | --- | --- |
| **`D1`** | `comfy/model_management.py` (GPU/SM·정밀도 판별) | SM89(L4) INT8/FP8 지원 판별, 24GB VRAM 상주 한계 |
| **`D2`** | `comfy_kitchen` CUDA INT8, `attention.py`, `--fast`, `--disable-dynamic-vram` | `cu126` eager 폴백(6배 저하), Dynamic VRAM 오프로드 스래싱(7.5배 저하), `PRIORITIZE_FP16` 전역 부작용 |
| **`D3`** | `Load LoRA`, `krea2/model.py` (`TextFusionTransformer` 등) | 단시퀀스 서브모듈(`seq_len=12`) 저정밀도 어텐션 우회 패치 |
| **`D4`** | `KSampler`, `EasyCache`, `Spectrum KSampler`, `Scheduled CFG` | `WrappersMP.CALC_COND_BATCH` 래퍼 등록 순서(EasyCache 최외곽 필수), `torch.compile` 충돌 |
| **`D5`** | 단일 `TE → DiT → VAE` 파이프라인 | 단계별 로드/인코딩/디노이징/디코딩 시간 분해 기준선 |
| **`D6`** | 다단계 복합 그래프(생성→확대→VFI→편집) | 중복 인코딩 제거, 모델 전환 최소화 |

## 2. 검증된 필수 환경 · 옵션 (Colab L4 기준 실측)

| 항목 (`D` 깊이) | 필수 설정 | 미적용 시 현상 (실측) | 근거 |
| --- | --- | --- | --- |
| **PyTorch CUDA 빌드 (`D1`·`D2`)** | `cu130` 이상 (`--index-url https://download.pytorch.org/whl/cu130`) | `cu126`에서 ComfyUI 0.47+ (`comfy_kitchen`)이 Turing/Ada(L4 SM 8.9) CUDA/Triton INT8 커널을 비활성화해 `eager` 폴백 → **~186s vs ~31s (6배 저하)** | `comfy_server.log`: `comfy_kitchen backend cuda: {'available': True, 'disabled': False}` 확인 필수 |
| **Dynamic VRAM 비활성화 (`D2`·`D5`)** | `--disable-dynamic-vram` | L4에서 동적 오프로딩 반복으로 **~232s → ~31s (7.5배 저하)** | MOSS-Image + Spectrum + LoRA 워크플로우 실측 |

## 3. MOSS-Image + Spectrum 주요 커스텀 노드

- `https://github.com/sorryhyun/ComfyUI-MOSS-Toolkit.git` (`MOSSImageLoader`, `MOSSLoRA`)
- `https://github.com/sorryhyun/ComfyUI-Spectrum-KSampler.git` (`MossSpectrumKSampler`)
- `https://github.com/Rkkss/ComfyUI-Spectrum-MOSS.git`
- `https://github.com/kijai/ComfyUI-KJNodes.git` (`MOSS-Image Prompt Weight` / `MOSS-Image Prompt Builder KJ`)

## 4. GPU별 권장 ComfyUI 모델 매핑 (`unverified_ref`, `ComfyUI-Colab-Milestones` 기준)

| GPU | 권장 대상 | 비고 |
| --- | --- | --- |
| **T4 16GB** | Anima 기본 T2I (1장) | 포즈·참조는 단계별 분리 통과 후 조합 |
| **L4 24GB** | MOSS-Image (INT8), Krea 2 Turbo (FP8), Qwen-Image-2.1 (INT8), MiniMax H3 (INT8, 960×544, 124f, Turbo 8-step) | 무거운 깊이/편집은 1MP 안팎·배치 1부터 |
| **A100 40/80GB · G4 96GB** | LTX 2.5 영상(BF16 Motion Track / Ingredients), MiniMax H3 다중 참조·이미지 편집 | 40GB에서 BF16 부담 시 80GB/G4 또는 오프로드 |

## 5. 모델 횡단 ComfyUI 함정 요약 (`ISSUE-004` / `006` / `007`)

| 이슈 (`D` 깊이) | 영향 범위 | 핵심 원인 (코드 위치) | 필수 우회 / 패치 |
| --- | --- | --- | --- |
| **ISSUE-004 (`D2`·`D4`)** | Anima BF16, Krea 2 FP8 (`--fast fp16_accumulation`) | `comfy/model_management.py:551-558`이 `PRIORITIZE_FP16=True`를 전역 설정해 BF16→FP16 전환(Anima 168회 `FP32↔FP16` 캐스트로 **37% 저하**, Krea 2 그레인·환각). `TorchCompileModel + EasyCache`는 `nodes_easycache.py:60, 85`로 Dynamo `recompile_limit(8)` 초과. | Anima `--fast` OFF / Krea 2 safe `--fast`만 사용(또는 `PRIORITIZE_FP16=False`). `TorchCompile + EasyCache`는 `@torch.compiler.disable` 필수. |
| **ISSUE-006 (`D4`)** | `EasyCache` + `split` CFG 병용 전 모델 | `split` CFG 래퍼가 `EasyCache`보다 바깥(먼저) 등록되면 `uncond` 호출에서 `skip_current_step=False`가 초기화되어 비대칭 반점 노이즈 붕괴 및 가속 배율 반감 발생. | `WrappersMP.CALC_COND_BATCH`에서 **`EasyCache`를 최외곽(먼저)** 등록. |
| **ISSUE-007 (`D2`·`D3`)** | Krea 2 (`--use-sage-attention`) | `attention.py:740`에 `smooth_k=False` 하드코딩 + `krea2/model.py:99-100, 157-166` `TextFusionTransformer`(`seq_len=12`) 미우회 + 미정규화 `v` 노출 → NaN/검은 화면 붕괴. | 전역 `--use-sage-attention` 금지. 패치 시 `TextFusionTransformer` `low_precision_attention=False` + `smooth_k=True` (`+13.82 dB`). |
