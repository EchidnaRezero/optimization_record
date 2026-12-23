# MOSS-Image — Issues

## 1. PyTorch `cu126` 사용 시 CUDA/Triton INT8 커널 비활성화 (~6배 저하)
- **증상**: Colab L4 (SM 8.9)에서 1장 생성이 ~31초가 아닌 **~186초**로 급격히 느려짐.
- **원인**: ComfyUI 0.47+ (`comfy_kitchen`)이 `cu126` 빌드에서 Ada(SM 8.9) CUDA/Triton INT8 커널을 비활성화하고 `eager` 모드로 폴백함.
- **해결**: `torch`를 반드시 `cu130` 이상으로 설치하고 `comfy_server.log`에서 `comfy_kitchen backend cuda: {'available': True, 'disabled': False}` 확인.

## 2. Dynamic VRAM 기본 활성화 시 L4 ~7.5배 저하
- **증상**: MOSS-Image + Spectrum + LoRA 워크플로우가 **~232초** 소요.
- **원인**: Dynamic VRAM의 반복적인 동적 오프로딩 오버헤드.
- **해결**: ComfyUI 기동 시 `--disable-dynamic-vram` 플래그 필수 지정 (`~232s → ~31s`).

## 3. LoRA 교체 시 간헐적 `model_patcher.cleanup()` 크래시
- **해결**: 서버 실행을 자동 재시작 루프(`while True`)로 감싸 2초 내 복구.
