# 정량 지표와 Host·GPU 계측 구조

> `bench_templates/`([index.md](../bench_templates/index.md))의 공통 정량 지표가 실제 실행 시간 구간과 Host·GPU 하드웨어의 어느 위치에 대응하는지 정리합니다.
> 진단 깊이(`D1~D6`)와 `weights` 경계는 [optimization-layers.md](optimization-layers.md)를 참조하세요.

## 1. 사용자 입장 시간 관점 (모달리티별)

![사용자 입장 시간 관점 — 모달리티별 구간 분해](metrics-time-by-modality.svg)

- **공통 원본 시간**: 첫 1회 실행(`first_ms`, 로드·JIT 포함)과 준비 후 2~3회 평균(`repeat_ms`), 그리고 `stages.<구간>.ms`는 전 모달리티 공통으로 기록합니다.
- **모달리티 대표 속도**: 같은 시간을 모달리티별로 비교하기 편한 단위로 환산합니다.
  - **Image (`t2i_default`)**: `s_per_img`(장당 총 시간) · `s_per_fwd`(모델 1회 통과 시간)
  - **LM (`lm_default`)**: `ttft_ms`(첫 토큰 대기, `prefill`) · `tok_per_s`(초당 생성 토큰, `decode`)
  - **Audio (`tts_default`)**: `ttfa_ms`(첫 소리 대기) · `rtf`(생성 시간 ÷ 음성 길이)

## 2. GPU 메모리 · 시스템 RAM 단순 관점 (모달리티별)

![GPU 메모리와 시스템 RAM 단순 관점 — 모달리티별 비교](metrics-memory-simple.svg)

- **메모리는 전 모달리티가 동일한 공통 이름을 씁니다**:
  - `peak_vram_gib`: GPU 장치 전체 최대 점유 (OOM 판단 기준, 공통 필수)
  - `peak_ram_gib`: 시스템 RAM 최대 점유 (CPU 오프로딩 병목 판단 기준, 공통 필수)
  - `peak_alloc_gib`: PyTorch 순수 텐서 할당 피크 (커널·메모리 튜닝 시 선택)
  - `kv_cache_gib`: LM 실행 시 `peak_vram_gib` 내부에서 KV cache가 차지하는 세부 몫

## 3. Host ↔ PCIe ↔ GPU 내부 세부 구조 (전송량 · 사용률)

![Host ↔ PCIe ↔ GPU 내부 구조 및 병목 진단 프로브 위치](host-gpu-architecture.svg)

`HardwareProbe`([probes.py](../src/optimization_record/probes.py))가 NVML로 수집하는 선택 프로브 지표는 그림의 3개 구역에 대응합니다(가상화 환경에서 미지원 항목은 자동 생략).

| 구역 | 프로브 지표 | 병목 해석 |
| --- | --- | --- |
| **PCIe 버스** (`16~64 GB/s`) | `pcie_rx_mbs` (H2D), `pcie_tx_mbs` (D2H) | 지속 상승 시 Dynamic VRAM·오프로드 왕복 병목 |
| **VRAM 버스** (`300~1,800 GB/s`) | `peak_vram_gib`, `mem_util_pct` | `mem_util_pct` 높고 `power_w` 낮으면 VRAM 대역폭 바운드 |
| **SM · 연산 코어** | `gpu_util_pct`, `power_w` | `gpu_util_pct` 낮으면 CPU·로딩·전송 대기, Tensor Core 대신 CUDA Core 폴백 시 속도 급락 |
