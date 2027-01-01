# Project Direction — optimization_record

## 1. 목적

`(모델 × GPU × 태스크)`별로 실전 추론 및 학습(`D4`) 최적화 조합을 실측·관리하고, 다른 프로젝트가 바로 가져다 쓸 수 있는 검증된 실행 레시피와 기준선을 제공하는 허브다.

## 2. 4가지 핵심 목표

각 `(모델 × GPU × 태스크)` 슬롯은 다음 4가지에 답한다.

1. **`baseline` (정상 기준선)**: `D5`(기본 단일 태스크, 예: `TE → DiT → VAE`) 또는 `D6`(LLM 복합 태스크 프리셋) 기준으로 단계별(`stages`) 정상 성능 범위를 측정한 초대 기준선. 이상 징후 시 어느 단계가 벗어났는지 판단하는 잣대다.
2. **`envelope` (고품질 한계)**: 품질 타협을 최소화했을 때 OOM 없이 동작하는 상한(정밀도·해상도/컨텍스트, 학습이면 LoRA rank·batch).
3. **`practical` (실전 챔피언 조합)**: 타깃 GPU에서 실전 예산(시간·VRAM·품질 유지) 안에 드는 가장 균형 잡힌 조합과 실행 레시피.
4. **`avoid` (비추천·금지 조합)**: 계획대로 실행했으나 성능 저하, 품질 붕괴, OOM이 확인되어 쓰지 않기로 확정한 옵션·조합.

## 3. 병목 진단 렌즈 · 정적 파일 경계 · 엔진 분리

- **`D1~D6` 진단 렌즈, `D3` 내부 `L1~L7`, `weights` 정적 파일 경계**의 정의와 실전 Top-down 진단 흐름은 [optimization-layers.md](optimization-layers.md)를 단일 기준으로 참조한다.
- **기법 풀 vs 대형 엔진**: 개별 기법은 [techniques/catalog.json](../techniques/catalog.json) 단일 풀에서 `depths: [...]`로 관리하고, 대형 엔진(ComfyUI·vLLM 등)은 `docs/reference/engines/`에 별도로 둔다.

## 4. 모델 확장 및 운영 원칙

- **모델 확장 (`family` → `model_key` → `weights.quant`)**: 세대·크기가 바뀌면 새 `model_key`(`qwen4_35b_a3b`, 추후 `qwen5_...`)로 독립 추가하되 `family`로 횡단 조회하고, 같은 모델의 양자화 변형은 동일 `model_key` 안에서 `weights.quant`로 비교·추적한다.
- **챔피언 방어전 (Champion-Challenger)**: 같은 `(모델 × GPU × 태스크)` 안에서 기준선(`baseline`)을 초대 챔피언으로 두고 최적화 옵션을 `on/off`/`swap`해 비교한다. 모델 간 `vs` 비교는 챔피언 방어전에 섞지 않는다.
- **실험과 이슈의 분리**: 계획대로 실행한 결과는 좋든 나쁘든 `experiments/<exp_id>/`에 기록하고, 실행 자체를 막는 예상 밖의 사고만 `issues/<exp_id>/`로 분리해 보조 에이전트(`issue-worker`)가 처리한다.
- **데이터 정형화 및 코드 렌더링**: 실험·이슈·기법·벤치마크는 `src/optimization_record/schema.py`의 정형 JSON으로만 기록하고, 리포트(`report.md`, `issue.md`)와 허브(`models/`)는 `optrec build`가 결정론적으로 생성한다.
