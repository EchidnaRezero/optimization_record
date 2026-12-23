# Muse-Glimmer-1.5-30B — Overview

> 상세 구동 스펙·외부 웨이트 출처: [model_info.md](model_info.md) · 트러블슈팅: [issues.md](issues.md)

## GPU별 검증된 실행 조합

| GPU | 상태 | 엔진 · 기법 조합 | Peak VRAM | 속도 | 품질 (수학 26문항) | 레시피 | 실험 HTML |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Colab G4 (RTX PRO 6000 Blackwell 96GB)** | `analyzed` | `vLLM` (`0.36.0rc1.dev479`) + `BF16` + `kv_cache=auto` + `max_model_len=131072` + `max_num_seqs=8` | `79,831 MiB` (KV `20.79 GiB`) | 단일 `25.0 tok/s` / `conc=8` **`177.3 tok/s`** | **167 / 182점** (91.76%, 만점 23/26) | *(실행 스크립트 보강 예정)* | [report.html](../../experiments/qwen4-vs-muse__vllm-math26__2026-12/report.html) |

## 주의사항

- `reasoning_parser=muse`, `tool_call_parser=muse` 지정 (Q0 math 3/3, tool 5/5, mm_json 통과).
- `max_model_len=131072` 설정에서 초장문 추론 시 `finish_reason=length` 절단 주의 ([issues.md](issues.md)).
