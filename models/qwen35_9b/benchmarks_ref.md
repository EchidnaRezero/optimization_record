# Qwen3.5-9B 벤치마크 및 실측 기록 (Benchmarks)

## 요약

Colab `NVIDIA L4 (24 GB VRAM)`에서 수행된 검증 실험 2건의 실측 기록이다.

1. `20261128_01_stage1_yuina_hbr` (2026-11-28, `verified`): HF Frozen TE + Projector + Qwen-Scope SAE 진단 실측 (`experiments/case_studies/runs/20261128_01_stage1_yuina_hbr/REPORT.md`).
2. MOSS-Image INT8 추론 및 LoRA 블록·헤드 마스킹 실험 (2026-12-16): ComfyUI INT8 생성 속도·VRAM, 42블록 교차검증, 헤드 마스킹 및 선택 학습 프리셋 (`MOSS_LORA_BLOCK_FINDINGS.md`).

---

## 1. 하드웨어 · VRAM · 실행 시간 실측

모든 수치는 **Colab NVIDIA L4 (24 GB VRAM)** 환경 실측치다.

| 구성 | 실행 환경 / 체크포인트 | VRAM | 추론 시간 | 비고 / 출처 |
|---|---|---|---|---|
| **HF Frozen TE + Projector** | `OpenMOSS-Team/MOSS-Image-Base/text_encoder` (`Qwen3_5Model`, 32 layers) + `text_embedder.proj` | `15.91–17.26 GB` | 미기록 | `20261128_01_stage1_yuina_hbr` |
| **ComfyUI MOSS-Image INT8 전체 파이프라인** | `moss_image_base_int8_convrot.safetensors` + `qwen3.5_9b_int8_convrot.safetensors` + `flux2-vae.safetensors` (`torch 2.14.1+cu130`, `comfy_kitchen` CUDA INT8) | 피크 `5.86 GB` | 1장 약 `28.5초` | `MOSS_LORA_BLOCK_FINDINGS.md` (2026-12-16) |
| *(참고 비교)* **ToriiGate-0.5 (VLM)** | `Minthy/ToriiGate-0.5` | `9.18 GB` | 미기록 | 동일 L4 세션 (`20261128_01_stage1_yuina_hbr`) |
| *(참고 비교)* **Qwen-Scope SAE** | `Qwen/SAE-Res-Qwen3.5-9B-Base-W64K-L0_50` (`L24`, `L31`) | 미기록 | 미기록 | 복원 코사인(`recon cos`): `L24 = 0.701`, `L31 = 0.719` |

---

## 2. Stage 1 TE · Projector · SAE 진단 실측 (`20261128_01_stage1_yuina_hbr`)

출처: `experiments/case_studies/HISTORY.md`, `experiments/case_studies/runs/20261128_01_stage1_yuina_hbr/REPORT.md` (2026-11-28, Colab L4, 상태 `verified`).

### 2.1 캡션 형식별 출력 노름 및 어순 안정성
- **Character span output norm (MOSS TE + Projector)**:
  - `layout_json`: `568.6`
  - `natural`: `476.3`
  - `danbooru_tags`: `463.1`
- **캐릭터 선배치 어순 안정성**: 캐릭터 묘사를 프롬프트 앞단에 배치할 경우 후단 장면/배경 텍스트 변경에 따른 인과 드리프트 `0.00` (`stability_cos = 1.00000`).

### 2.2 Headgear / Color Bleed 및 Surgical Layer Steering
- **`headgear` / `blue headgear`**:
  - 시각 검증 10-trial LR/RL 풀에서 baseball cap으로 어텐션 `55.1%` 누수 (Yuina win `3/10`).
  - `L16–L24` 구간에서 `baseball cap` 방향 레이어 드리프트 급등; `head` 서브워드가 cap 편향의 `72–100%` 주도.
- **`blue hair ornament`**:
  - `blue hair`와의 mean-centered cosine: `+0.906`.
  - Top-50 SAE 특징 공유 수 (`blue hair` 대비): `42/50` (`L24`), `38/50` (`L31`).
  - Activation Patching 결과: `L4→L8`에서 `blue`가 인접 `hair` 토큰으로 복사되며, 이것이 `L31` 최종 bleed의 `88%`를 차지.
  - VLM 시각 어텐션상 파란 머리 캐릭터 활성화 비중: `61%`.
- **검증된 대안 표현**:
  - `decorative gold and blue hairpiece` (단독 `hairpiece` / `hair ornament`: cap 대비 Yuina win `10/10`, 어텐션 비중 `70.9% / 69.0%`).
- **Live Surgical Layer Steering (`α = 0.5`, 프롬프트 무변경)**:
  - `L4–L16` 적용: `blue hair ornament` `39.5% → 55.9%`.
  - `L8–L24` 적용: `headgear` `41.8% → 83.2%`.
  - `α = 1.0`은 overshoot 발생.

### 2.3 속눈썹 표현 및 공식 스타일 코드
- **`yuina eyelashes`**: `[eyelashes inside yuina eyelashes]`는 `eyelashes`와 코사인 `+0.877`, 마스카라 편향 `+0.532`(최저).
- **일반 속눈썹 표현**: `eyelashes` / `long eyelashes` (`+0.536` anime eyes) vs `thick/heavy upper eyelashes` (`+0.714–0.773` 마스카라 드리프트).
- **공식 스타일 코드 (`@mcsto1y`, `@sty1ecg`, `@sscg2a`)**: 5토큰 분해, `+0.25–0.28` (순수 노이즈).

### 2.4 Tagger vs VLM 정렬 (`pixai-tagger-v1.0` vs `ToriiGate-0.5`)
- Danbooru GT 태그와 `ToriiGate-0.5` 캡션 간 post-projector cosine alignment: **`0.845`**.

### 2.5 작가 인식 (Anima `LLMAdapter` vs MOSS `Qwen3.5-9B`)
- **MOSS Official TE (`Qwen3.5-9B`)** (텍스트 제거 시각 검증 풀):
  - 주류 작가 인식: `wlop` `18/18`, `shinkai_makoto` `12/12`, `oda_eiichirou` `15/18`, `yoneyama_mai` `14/18`.
  - 니치 Danbooru 작가 미인식: `ciloranko` `48.5%`, `mx2j` `47.3%`.
- **비교: Anima (`Qwen3-0.6B + 6-layer LLMAdapter`, 118 tensors)**:
  - Danbooru 작가 분리도 `mean off-diag = +0.289` (`wlop` `+0.167`, `asteroid_ill` `+0.236`, `healthyman` `+0.276`, `kidmo` `+0.278`, `munikomamu` `+0.311`).

### 2.6 체형 · 근육 키워드 스트레스 테스트 (`mgh9324` + 극단적 보디빌더)
18 trials/kw 기준 실측:

| 테스트 조건 | 키워드 / 문장 | 실측 지표 |
|---|---|---|
| `mgh9324` Heavy vs Slim/Toned | `muscular` | `#29 vs #09 = 68.2%`, `vm = 0.498` |
| `mgh9324` Heavy vs Slim/Toned | `muscular female` | `65.5%`, `vm = 0.464` |
| `mgh9324` Heavy vs Slim/Toned | `fitness` / `fitness body` | `vm = 0.377–0.401` (배경 분산) |
| 극단 여성 BB 3명 + 극단 남성 BB 1명 vs `mgh9324` | `female bodybuilder` | `58.7%` (`17/18` 극단 여성 BB 선호) |
| 극단 여성/남성 BB vs `mgh9324` | `muscular female` | `54.5%` (`14/18` 극단 여성 BB 선호) |
| 극단 여성/남성 BB vs `mgh9324` | bare `muscular` / `muscular build` | 남성 BB share `45.9% / 45.2%` (slim `#09` 대비 `54.0%`) |
| 극단 여성/남성 BB vs `mgh9324` | `toned` / `toned build` | `37.0%`, 극단 여성 BB win `0/18`, 남성 share `31.2%` |
| 극단 여성/남성 BB vs `mgh9324` | `athletic` / `athletic build` / `athletic physique` | `43.1–43.4%`, 극단 여성 BB win `3–4/18`, 남성 share `34.5–35.9%` |
| 자연어 문장 비교 | `She has a toned build / physique` | `vm = 0.441–0.443` |
| 자연어 문장 비교 | `She has an athletic build / body / physique` | `vm = 0.419–0.424` |
| 자연어 문장 비교 | bare `She is athletic / toned` | `vm = 0.390–0.398` (`body`/`build`/`physique` 간 차이 `±0.3%p`) |

---

## 3. MOSS-Image DiT 블록 · LoRA 헤드 마스킹 · 검증된 선택 학습 프리셋

출처: `MOSS_LORA_BLOCK_FINDINGS.md` (2026-12-16, Colab L4).

### 3.1 42블록 다장면 교차 검증
- 5장면 교차 검증 상관계수:
  - IP 4명 장면 간: `ρ = 0.905`
  - LoRA 장면 간: `ρ = 0.890`
  - IP vs LoRA: `ρ = 0.897`
- 5장면 Top-12 공통 교집합 블록: `25, 28, 30..36, 40`.
- 블록별 대표 활성 변화:
  - `B10, B13`: `yuina_v6`에서 `blonde hair` 활성 `2.5배` 급등; `drop B13` 하체 변화 1위.
  - `19..21`: `yuina_v6` 적용 시 캐릭터 이름·체형 어텐션 `4~5배` 급등.
  - `25..36`: `only_25_36` 12블록만으로 유이나·키류 정체성 복원; `drop B27/B28` 얼굴 변화 1·2위.

### 3.2 혼합 LoRA 헤드 마스킹 Sweet Spot
- 대상: `Kamome33/yuina_moss_v6` vs `Kamome33/myh_moss_v3`, `q/k/v/o` LoRA 변화량 42블록 × 24헤드(= `1,008` 헤드, 각 `128`차원) 코사인 유사도.
- 유사도 분포: `min = -0.034`, `median = 0.024`, `max = 0.396` (블록 `37..41`에서 최고 `0.20~0.40`).
- 육안 검증 완료된 Sweet Spot (`q/k/v/o` 임계 초과 헤드 0 마스킹, MLP `ffn_up_gate`/`ffn_down` 유지):
  - `sim > 0.05`: `424 / 1,008` 헤드 OFF
  - `sim > 0.00`: `840 / 1,008` 헤드 OFF

### 3.3 `sorryhyun/anima_lora` 검증된 선택 학습 TOML 프리셋
기본 전체 학습은 42블록 (`252` Linear).

| 프리셋 | `targets` 정규식 | 대상 블록 수 (비율) | 비고 |
|---|---|---|---|
| **1) 순수 캐릭터 정체성 + 마감** (`mod_rank = 0`) | `layers\.(2[5-9]\|3[0-9]\|40\|41)\.proj\.(q\|k\|v\|o\|ffn_up_gate\|ffn_down)` | `17`블록 (`40.5%`) | `0..24` 역전파 생략, 속도 `+25~40%`, VRAM 절감, 약 `57 MB` |
| **2) 초경량 순수 정체성** | `layers\.(2[5-9]\|3[0-6])\.proj\.(q\|k\|v\|o\|ffn_up_gate\|ffn_down)` | `12`블록 (`28.6%`) | 약 `40 MB` |
| **3) 얼굴 + 앞단 체형/앞머리 포함** (`0..7`, `37..41` 제외) | `layers\.(8\|9\|1[0-3]\|1[8-9]\|2[0-9]\|3[0-6])\.proj\.(q\|k\|v\|o\|ffn_up_gate\|ffn_down)` | `25`블록 | 앞단 체형·앞머리(`8..13`, `18..24`) 포함 |
