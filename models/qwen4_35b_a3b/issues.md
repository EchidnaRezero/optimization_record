# Qwen4-35B-A3B — Issues

> 출처: 2026-12-17 RTX PRO 6000 Blackwell RunPod 실측 포스트모템 및 병목 리포트

## 1. vLLM 기동 및 스토리지 병목
- **`--trust-remote-code` 누락 및 `uv venv` 내 `pip` 미포함**: `Qwen4Tokenizer` 커스텀 코드 로드에 `--trust-remote-code` 필수.
- **FUSE 볼륨 auto-prefetch 비활성화**: `/workspace`가 FUSE(MooseFS)일 때 safetensors 자동 prefetch가 꺼져 로딩 속도 저하(`69.6s`) → `--safetensors-load-strategy=prefetch` 명시.
- **FlashInfer JIT 캐시 미지정**: 기본 `/root/.cache/flashinfer`에 쌓여 Pod 재생성 시 CuTe-DSL/sampling/Triton JIT(~120s) 반복 → `FLASHINFER_WORKSPACE_BASE=/workspace/.cache/flashinfer` 지정.

## 2. 추론 파라미터 및 토큰 절단
- **임의 `max_tokens=8192` / `--max-model-len 65536` 상한**: Reasoning 토큰 비중이 90% 이상에 달해 고난도 문항이 `finish_reason=length`로 잘림 → 모델 기본 컨텍스트 사용 및 임의 `max_tokens` 제한 제거.
- **`temperature=0` 탐색 루프**: 어려운 수학 문항에서 반복 탐색 발생 → 공식 `generation_config.json` (`temperature=1.0, top_p=0.95, top_k=20`) 적용으로 해결.

## 3. PyTorch 훅 / 원격 운영 주의사항
- **`Qwen4MoeTextTopKRouter.forward()` 3-튜플 반환**: 호출부가 `(router_logits, router_scores, router_indices)` 중 `output[1], output[2]`만 사용하므로, `logits`만 수정하는 훅은 효과가 없음 (`softmax` + `topk` + 정규화 재계산 필요).
- **원격 SSH `pkill -f` 자기 매칭**: `pkill -f "[s]cripts/..."` 패턴 사용.
- **멀티턴/배치 중간 저장 필수**: 문항 완료 즉시 원자적(`.tmp` → replace) 저장 및 마지막 턴 `tool_choice="none"` 마무리.
