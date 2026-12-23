# 지표 및 기록 가이드라인 (Metrics Guideline)

이 문서는 `optimization_record`에서 아키텍처별 실측 데이터를 일관되게 비교하고, 스키마 변경 없이 신규 모델·실험의 고유 지표를 기록하기 위한 기준입니다.

## 1. 공통 필수 코어 필드

모든 `run_record.json`은 모델 계열과 실행 모드(`inference` / `train`)에 관계없이 다음 공통 필드를 기록합니다.

| 필드 | 단위 / 값 | 설명 |
| --- | --- | --- |
| `active_ms` | ms | 콜드 스타트를 제외한 실제 실행 시간 (`latency_ms - cold_start_ms`, 파생 속성) |
| `cold_start_ms` | ms | 모델 로드·컴파일 등 최초 1회 초기화 시간 (웜 실행 시 `0.0`) |
| `peak_gpu_memory_mib` | MiB | 실행 중 측정된 최대 GPU 메모리 사용량 |
| `peak_cpu_memory_mib` | MiB | 실행 중 측정된 최대 호스트(CPU) 메모리 사용량 |
| `gpu_utilization_pct` | % (`0`~`100`) | 실행 구간 평균 GPU 사용률 |
| `status` | `ok` \| `oom` \| `error` | 실행 종료 상태 (실패·OOM 실행도 삭제하지 않고 그대로 보존) |

## 2. 오픈 스키마 원칙 (Open-Schema Rule)

`run_record.json`의 도메인별 `metrics`와 `quality`는 **오픈 딕셔너리(open dict)**입니다.

- 해당되는 경우 아래 **권장 표준 키**를 우선 사용합니다.
- 표준 키에 없는 **실험 고유 추가 지표**는 코어 스키마를 수정하지 말고, `experiments/<exp_id>/design.md`에 정의(이름·단위·측정 방식)한 뒤 `run_record.json`의 `metrics` 또는 `quality`에 커스텀 키로 직접 기록합니다.

## 3. 도메인별 권장 표준 키

| 도메인 | 권장 키 | 설명 |
| --- | --- | --- |
| **SLM / VLM 추론** | `ttft_ms`, `tpot_ms`, `tok_per_s`, `concN_tok_per_s`, `kv_cache_gib`, `input_tokens`, `output_tokens`, `reasoning_tokens`, `finish_reason` | 첫 토큰 지연(`ttft_ms`), 토큰당 생성 지연(`tpot_ms`), 단일/동시성 처리량(`concN_tok_per_s`, 예: `conc4_tok_per_s`), KV 캐시 사용량, 토큰 수 및 종료 사유(`input_tokens`·`output_tokens`·`reasoning_tokens`·`finish_reason`은 최상위 필드 사용 가능) |
| **Image / Video / Audio DiT 추론** | `e2e_s`, `seconds_per_image`, `audio_sec`, `video_sec`, `rtf`, `ttfa_ms`, `s_per_step`, `resolution`, `steps`, `frames` | 전체 생성 시간(`e2e_s`), 장당 생성 시간, 생성 오디오/영상 길이, 실시간 배율(`rtf`), 첫 오디오 지연(`ttfa_ms`), 스텝당 시간(`s_per_step`), 해상도·스텝·프레임 설정 |
| **VLA 추론** | `control_latency_ms`, `hz`, `action_chunk_size` | 제어 루프 지연 시간, 초당 제어 주파수(`hz`), 1회 추론당 출력 액션 청크 크기 |
| **학습 (`mode="train"`)** | `step_ms`, `tokens_per_sec`, `samples_per_sec`, `mfu_pct`, `effective_batch_size`, `loss` | 스텝당 소요 시간, 토큰/샘플 처리량, 모델 FLOPs 활용률(`mfu_pct`), 유효 배치 크기, 손실 값 |

## 4. 단독 실행 vs 파이프라인 분리 (`execution_scope` & `stages`)

프론트엔드 인코더(예: SLM 텍스트 인코더), 어댑터, 코어 모델, 디코더(VAE/Vocoder), 엔진 오버헤드가 섞이면 모델 자체 성능과 플랫폼 비용을 구분할 수 없습니다.

- `execution_scope`:
  - `standalone`: 단일 모델 코어만 단독으로 측정한 실행
  - `pipeline`: 인코더 → 어댑터 → 코어 모델 → 디코더 등 다단계 파이프라인 전체를 측정한 실행
- `stages` (선택 항목, 파이프라인 및 오버헤드 분해 시 기록): 각 단계를 `{name, component, elapsed_ms, peak_gpu_memory_mib}` 구조로 기록합니다.
- 엔진/플랫폼 자체 오버헤드(예: ComfyUI 그래프 스케줄링, vLLM 요청 큐·전처리 지연)는 `platform_overhead_ms`로 분리 기록합니다.

## 5. 정량화하기 어려운 품질 평가

화풍, 오디오 자연스러움, 영상 일관성, 문장 톤처럼 **숫자 등급으로 환원하기 어려운 품질**은 임의의 점수나 등급을 강제로 부여하지 않습니다.

- 대신 비교 가능한 원본 샘플을 `raw/<run>/artifacts/` 아래에 저장합니다.
- 지원 대상 종류: `image`, `audio`, `video`, `text`, `heatmap`.
- 기준(baseline) 실행과 후보 실행에서 동일한 `label` 키로 매칭해 사람이 직접 대조·검수할 수 있도록 기록합니다.
