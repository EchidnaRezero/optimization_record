# Project Direction — optimization_record

## 1. 목적

`(모델 × GPU × 태스크)`별로 실전 추론 및 학습(`D4`) 최적화 조합을 실측·관리하고, 다른 프로젝트가 바로 가져다 쓸 수 있는 검증된 실행 레시피와 기준선을 제공하는 허브다.

## 2. 챔피언 슬롯의 4가지 핵심 목표 (`models/`)

각 `(모델 × GPU × 벤치마크)` 슬롯은 다음 4가지에 답한다.

1. **`baseline` (정상 기준선)**: 표준 단계(`stages`)별로 정상 성능 범위를 측정한 초대 기준선. 이상 징후 시 어느 단계가 벗어났는지 판단하는 잣대다.
2. **`envelope` (고품질 한계)**: 품질 타협을 최소화했을 때 OOM 없이 동작하는 상한(정밀도·해상도/컨텍스트, 학습이면 LoRA rank·batch).
3. **`practical` (실전 챔피언 조합)**: 타깃 GPU에서 실전 예산(시간·VRAM·품질 유지) 안에 드는 가장 균형 잡힌 조합과 실행 레시피.
4. **`avoid` (비추천·금지 조합)**: 계획대로 실행했으나 성능 저하, 품질 붕괴, OOM이 확인되어 쓰지 않기로 확정한 옵션·조합.

## 3. 4대 관리 체계 (뭘 잴 거고 · 어떤 걸 쓸 거고 · 어디서 잴 거고 · 결과)

진단 깊이(`D1~D6`), 아키텍처 내부(`L1~L7`), `weights` 경계 정의는 [optimization-layers.md](optimization-layers.md)를 단일 기준으로 참조한다.

| 축 | 핵심 질문 | 관리 단위 및 내용 | 갱신 · 불변 원칙 |
| --- | --- | --- | --- |
| **`bench_templates/`** | **뭘 잴 거고** | `bench_templates/common/`(`D1~D4` 공통 프로파일 골격·스크립트) + `bench_templates/<modality>/`(모달리티별 차이·추가/제외·정성 평가 출처/선별표). **`D1~D6` 전 깊이** 지원 | 실측이 쌓인 템플릿의 고정 입력·지표·선별표는 덮어쓰지 않고, 조건이 바뀌면 새 ID(`_v2` 등)로 버전 분리. 실험 시 필요한 템플릿만 취사선택 |
| **`techniques/`** | **어떤 걸 쓸 거고** | [techniques/catalog.json](../techniques/catalog.json) — 챔피언 조합을 이루는 개별 기법 단위(`depths: ["D1".."D6"]`, 요구 SM, 충돌, 런타임별 `impls`) | 실측·충돌 근거가 확인된 기법 위주로 등록. 기존 `id`는 참조 유지를 위해 변경·삭제 금지, 새 구현·충돌 누적 |
| **`runtimes/`** | **어디서 잴 거고** | `runtimes/<runtime>/` (`comfyui/`, `vllm/`, 추후 `sglang/`, `strata/`, `unsloth/`) — `overview.md`에 `D1~D6` 모듈 구조·병목 포인트·커스텀/패치 지점·필수 환경/함정 정리 (+ 부속 참고표) | 여러 모델이 공통으로 겪는 빌드·함정·커스텀 포인트 관리(`issues/`에서 공통 원인이 확인되면 승격). 특정 모델 1개 수치·레시피는 두지 않음 |
| **`models/`** *(+ `experiments/`)* | **실측 결과** | `(모델 × GPU × 벤치마크)` 슬롯별 챔피언 · `by_quant` · `envelope` · `avoid` · 실행 레시피 | `experiments/` 원본 JSON에서 `optrec build`로 자동 생성 (`Runtime` 칸에서 `runtimes/<runtime>/overview.md` 연결) |

## 4. 모델 확장 및 운영 원칙

- **모델 확장 (`family` → `model_key` → `weights.quant`)**: 세대·크기가 바뀌면 새 `model_key`(`qwen4_35b_a3b`, 추후 `qwen5_...`)로 독립 추가하되 `family`로 횡단 조회하고, 같은 모델의 양자화 변형은 동일 `model_key` 안에서 `weights.quant`로 비교·추적한다.
- **챔피언 방어전 (Champion-Challenger)**: 같은 `(모델 × GPU × 벤치마크)` 안에서 기준선(`baseline`)을 초대 챔피언으로 두고 최적화 옵션·실행기를 비교한다. 모델 간 `vs` 비교는 챔피언 방어전에 섞지 않는다.
- **실험과 이슈의 분리**: 계획대로 실행한 결과는 좋든 나쁘든 `experiments/<exp_id>/`에 기록하고, 실행 자체를 막는 예상 밖의 사고만 `issues/<exp_id>/`로 분리해 보조 에이전트(`issue-worker`)가 처리한다.
- **데이터 정형화 및 코드 렌더링**: 실험·이슈·기법·벤치마크 템플릿은 `src/optimization_record/schema.py`의 정형 JSON으로만 기록하고, 리포트(`report.md`, `issue.md`)와 허브(`models/`)는 `optrec build`가 결정론적으로 생성한다.
