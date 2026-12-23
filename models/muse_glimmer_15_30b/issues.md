# Muse-Glimmer-1.5-30B — Issues

## 장문 추론 시 `max_model_len=131072` 상한에 따른 `finish_reason=length` 절단
- **증상**: vLLM `max_model_len=131072` 설정에서 초장문 추론 요청이 최대 길이에 도달해 최종 답안 출력 전 `finish_reason=length`로 종료됨.
- **대응**: 장문 추론 워크로드에서는 요청별 `max_tokens` 임의 상한을 두지 않고, VRAM 여유가 허용하는 범위 내에서 `max_model_len` 또는 KV 캐시 양자화 옵션을 검토.
