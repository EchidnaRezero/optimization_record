# Anima — Overview (L4 Acceleration Summary)

> 출처: `XAI_DiT` Phase 1–3 Colab L4 24 GB 실측 보고서 요약 (`status: analyzed`, 본 저장소 내 raw `run_record.json` 미이관).

| GPU | 가중치 / 설정 | 소요 시간 | 속도 배율 | Peak VRAM | 품질 (PSNR / HF) | 상태 |
| --- | --- | ---: | ---: | ---: | --- | --- |
| L4 24GB | `anima-base-v1.0` BF16 기준 (`SDPA`, `--fast` OFF, 30s `euler/simple`) | `25.4–25.8 s` | `1.00×` | `5.37 GB` | 기준 (Ref) | `analyzed` |
| L4 24GB | BF16 + `EasyCache(t=0.20, s=0.20, e=0.80)` | `14.0–15.3 s` | `1.66–1.81×` | `5.39 GB` | `21.2–29.4 dB` / HF `0.83–0.94` | `analyzed` |
| L4 24GB | BF16 + `SchedCFG 60%` + `EasyCache 0.20` | `12.96 s` | `1.93×` | `5.37 GB` | `19.50 dB` | `analyzed` |
| L4 24GB | BF16 + `Spectrum d3_safe` (`d=3, ridge=0.50, warmup=8, stop=0.80`) | `16.88 s` | `1.44×` | `5.37 GB` | `23.37 dB` / HF `0.955` | `analyzed` |
| L4 24GB | BF16 + `20-step dpmpp_2m/simple` + `EasyCache` | `11.0 s` | `2.31×` | `5.37 GB` | 눈·손 선명, 붕괴 0건 | `analyzed` |
| L4 24GB | `INT8 ConvRot` (`SDPA` / `--use-ck-attention`) | `22.56 / 21.90 s` | `1.14 / 1.18×` | **`3.89 GB`** | `17.75 / 16.84 dB` | `analyzed` |
| L4 24GB | `turbo_v11_8step` / `4step_lora` | `5.99 / 5.18 s` | `4.30 / 4.97×` | `5.37 / 8.90 GB` | 증류 빠른 초안 | `analyzed` |

## 주의사항

- BF16 모델에서 `--fast fp16_accumulation` 및 전체 `--fast`는 **37% 속도 저하**를 유발하므로 반드시 OFF ([issues.md](issues.md)).
- `TorchCompileModel + EasyCache` 병용 시 Dynamo `recompile_limit(8)`에 도달하므로 `@torch.compiler.disable` 패치 없이 사용 금지.
- `--use-ck-attention`은 BF16 기준 56회 Q/K/V INT8 양자화 오버헤드로 `0.96×`, `15.05 dB` 저하가 발생하므로 SDPA 권장.
