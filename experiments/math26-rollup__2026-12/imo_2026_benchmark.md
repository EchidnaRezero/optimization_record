# IMO 2026 수학 추론 벤치마크 보고서

**실험일** 2026-12-21  
**평가 대상** IMO 2026 전 6문항 및 선별 3문항(P2·P3·P6, GPT 임의 선별 — 오픈웨이트 실행 시간 부담으로 일부 선별)  
**평가 척도** 문항당 0~7점, 전체 42점, 부분집합 21점

## 1. 핵심 요약

**자체 실측에서 `gpt-6.3-astra (low)`가 36/42점으로 가장 높은 점수를 기록했다.** 로컬 모델에서는 `Muse-Glimmer-1.5-30B BF16`이 28/42점으로 `Qwen4-35B-A3B-FP8`의 23/42점과 `Gemini Neon (Low)`의 26/42점을 상회했다.

| 평가 항목 | 주요 결과 |
|---|---|
| 전 6문항 최고점 | gpt-6.3-astra (low) **36/42** |
| 로컬 모델 최고점 | Muse-Glimmer-1.5-30B BF16 **28/42** |
| 선별 3문항 최고점 | gpt-6.3-astra (medium) **21/21**, 양쪽 조건 모두 만점 |
| 동일 추론 수준에서 확인된 최대 도구 개선폭 | Gemini Helium (Medium) **12→16/21**, +4점 |
| 추론 강도와 도구 조건 변경에 따른 개선폭 | gpt-6.1-terra (medium → ultra, numerical) **1→15/21**, +14점 |
| 최대 추론 수준에서도 미해결 | gpt-6-luna (max) **0/21**, 44분 중단 |
| 주요 병목 | P3의 일반적인 상·하계 증명, P6의 유한성 및 주기성 증명 |
| 외부 기준선 최고점 | Claude Fable 5, GPT-5.6 Sol (xhigh), Kimi K3 **42/42** |

### 주요 관측 결과

- **Muse**는 P1·P2·P4·P5에서 모두 만점을 받았다. P3·P6에서는 각각 131,072 total tokens에 도달해 최종 답안을 제출하지 못했다.
- **Qwen4**는 P3에서 199,411 completion tokens를 사용하고 정상 종료했으나 0점을 받았다. P6에서는 1점을 획득했다.
- **Astra**는 `medium`에서 Python 호출 없이 선별 3문항을 모두 해결했다.
- **Helium**은 Python을 23회 호출한 조건에서 P3의 일반적인 하계 증명을 완성했다. P6에서도 1점이 추가됐다.
- **Terra**는 `ultra`와 Python을 결합한 조건에서 P2·P3을 모두 해결했다.
- **Luna**는 `max`에서 Python을 13회 호출하고 44분간 실행했으나 유효한 증명을 완성하지 못했다.

> **채점 기준**  
> 자체 점수는 작업공간에 저장된 독립 채점 보고서의 확정 결과다. IMO 공식 문항별 세부 배점표는 제공된 자료에서 확인되지 않았다. 외부 기준선은 `deedy/imo-2026`의 독립 채점 결과를 사용했다. IMO 2026 실제 메달 커트라인도 작업공간에서 확인되지 않아 메달권 판정은 보류했다.

---

## 2. IMO 2026 전 6문항 리더보드

### 2.1. 자체 실측 — 2026-12-21

전 모델 `no_tool` 조건이다. 각 문항의 만점은 7점이다.

| 순위 | 모델 | 추론 수준 | P1 | P2 | P3 | P4 | P5 | P6 | 총점 /42 | 득점률 | 메달권 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | gpt-6.3-astra | low | 7 | 7 | 6 | 2 | 7 | 7 | **36** | 85.71% | 미확인 |
| 2 | Muse-Glimmer-1.5-30B BF16 | 추론 활성 | 7 | 7 | 0 | 7 | 7 | 0 | **28** | 66.67% | 미확인 |
| 3 | Gemini Neon | Low | 7 | 2 | 2 | 7 | 7 | 1 | **26** | 61.90% | 미확인 |
| 4 | Qwen4-35B-A3B-FP8 | Thinking ON | 7 | 2 | 0 | 6 | 7 | 1 | **23** | 54.76% | 미확인 |

#### 총점 분포

```text
                       0         10        20        30        40
                       ├─────────┼─────────┼─────────┼─────────┼─┤
Astra (low)            ████████████████████████████████████        36
Muse BF16              ████████████████████████████                28
Neon (Low)             ██████████████████████████                  26
Qwen4 FP8              ███████████████████████                     23
```

#### 실행 지표

| 모델 | 실행 환경 | 소요시간 | Completion tokens | Total tokens | 만점 문항 | 무응답 |
|---|---|---:|---:|---:|---:|---:|
| gpt-6.3-astra (low) | Codex CLI v0.179.0 | 436.8초 | — | — | 4/6 | 0 |
| Muse-Glimmer-1.5-30B BF16 | vLLM | 16,206.86초¹ | 382,750 | 384,744 | 4/6 | 2 |
| Gemini Neon (Low) | Antigravity / Gemini | 약 10분 | — | — | 3/6 | 0 |
| Qwen4-35B-A3B-FP8 | vLLM | 5,983.44초¹ | 628,187 | 629,476 | 2/6 | 0 |

¹ 로컬 모델의 소요시간은 각 문항의 `seconds` 합계다. Muse의 `concurrency`는 6, Qwen4는 8이다. 병렬 실행 전체의 실제 경과시간과 구분해야 한다.  
`—`는 해당 측정값이 제공된 기록에 없음을 의미한다.

Astra의 전체 실행시간은 P2·P3·P6 244.9초와 P1·P4·P5 191.9초의 합계다.

**근거 자료**

- [Astra low 및 Neon Low 채점 보고서](../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_astra_vs_neon_low.md)
- [Muse 채점 보고서](../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/grade_03_imo_no_tool.md)
- [Qwen4 채점 보고서](../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_03_imo_no_tool.md)
- [Frontier 실행 지표 종합 기록](upper_bound_summary.md)

### 2.2. 로컬 모델 문항별 실행 기록

#### Muse-Glimmer-1.5-30B BF16

| 문항 | 점수 | Completion tokens | Total tokens | 소요시간(초) | Finish reason |
|---|---:|---:|---:|---:|---|
| P1 | 7 | 10,481 | 10,831 | 450.51 | `stop` |
| P2 | 7 | 55,091 | 55,401 | 2,324.46 | `stop` |
| P3 | 0 | 130,720 | 131,072 | 5,537.84 | `length` |
| P4 | 7 | 20,716 | 21,092 | 878.72 | `stop` |
| P5 | 7 | 34,990 | 35,276 | 1,476.14 | `stop` |
| P6 | 0 | 130,752 | 131,072 | 5,539.19 | `length` |
| **합계** | **28/42** | **382,750** | **384,744** | **16,206.86** | |

P3·P6 모두 `response`가 빈 문자열이다. 추론 과정에서 생성된 내용은 채점에 반영되지 않았다.

정상 종료한 4문항에서는 모두 7점을 획득했다.

[원본 실행 JSON](../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_03_imo_2026_no_tool.json)

#### Qwen4-35B-A3B-FP8

| 문항 | 점수 | Completion tokens | Total tokens | 소요시간(초) | Finish reason |
|---|---:|---:|---:|---:|---|
| P1 | 7 | 44,613 | 44,847 | 476.26 | `stop` |
| P2 | 2 | 97,802 | 97,993 | 988.02 | `stop` |
| P3 | 0 | 199,411 | 199,648 | 1,666.80 | `stop` |
| P4 | 6 | 70,019 | 70,279 | 736.68 | `stop` |
| P5 | 7 | 126,861 | 127,027 | 1,200.15 | `stop` |
| P6 | 1 | 89,481 | 89,682 | 915.53 | `stop` |
| **합계** | **23/42** | **628,187** | **629,476** | **5,983.44** | |

전 문항이 `stop`으로 종료됐다. 가장 많은 토큰을 사용한 P3의 점수는 0점이었다.

[원본 실행 JSON](../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_03_imo_2026_no_tool.json)

### 2.3. 외부 기준선 — deedy/imo-2026

외부 저장소의 9개 실행 결과다. 자체 실측과 실행 환경, 도구 접근, 재시도 및 채점 절차가 다르므로 순위를 별도로 집계했다.

| 순위 | 모델 | 추론 수준 | P1 | P2 | P3 | P4 | P5 | P6 | 최종 /42 | 메달권 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | Claude Fable 5 | high (default) | 7 | 7 | 7 | 7 | 7 | 7 | **42** | 미확인 |
| 1 | GPT-5.6 Sol | xhigh | 7 | 7 | 7 | 7 | 7 | 7 | **42** | 미확인 |
| 1 | Kimi K3 | default | 7 | 7 | 7 | 7 | 7 | 7 | **42** | 미확인 |
| 4 | GPT-5.6 Sol Pro | xhigh | 7 | 7 | 2 | 7 | 7 | 7 | **37** | 미확인 |
| 5 | GPT-5.6 Sol | max | 7 | 7 | 1 | 7 | 7 | 1 | **30** | 미확인 |
| 6 | GPT-5.6 Sol | default | 7 | 4 | 2 | 7 | 7 | 1 | **28** | 미확인 |
| 7 | Meta Muse Spark 1.1 | xhigh | 7 | 2 | 1 | 7 | 7 | 2 | **26** | 미확인 |
| 8 | DeepSeek V4 Pro | max | 7 | 2 | 1 | 1 | 7 | 1 | **19** | 미확인 |
| 9 | xAI Grok 4.5 | xhigh | 7 | 2 | 2 | 0 | 1 | 1 | **13** | 미확인 |

#### 외부 실행시간 및 토큰

| 모델 | 최초 채점 /42 | 최종 채점 /42 | 유효 작업시간 | 전체 시간 | Output tokens |
|---|---:|---:|---:|---:|---:|
| Claude Fable 5 | 42 | **42** | 1.8 h | 2.5 h | 705k |
| GPT-5.6 Sol (xhigh) | 39 | **42** | 1.6 h | 3.8 h | 236k |
| Kimi K3 | 36 | **42** | 6.5 h | 17.4 h | 1,545k |
| GPT-5.6 Sol Pro (xhigh) | 37 | **37** | 2.1 h | 3.3 h | 621k |
| GPT-5.6 Sol (max) | 30 | **30** | 2.1 h | 2.1 h | 204k |
| GPT-5.6 Sol (default) | 28 | **28** | 1.0 h | 1.0 h | 80k |
| Meta Muse Spark 1.1 | 26 | **26** | 2.3 h | 2.3 h | 761k |
| DeepSeek V4 Pro | 19 | **19** | 8.9 h | 8.9 h | 2,013k |
| xAI Grok 4.5 | 13 | **13** | 2.6 h | 3.2 h | 606k |

- **유효 작업시간(Clean time)**은 증명 파일을 실제로 작성한 실행 라운드의 합계다.
- **전체 시간(Total time)**은 API 장애, 네트워크 중단, 재시도, 수정 라운드 등을 포함한다.
- **Output tokens**는 외부 `REPORT.md`의 표기 단위를 유지했다.

#### 최초 제출과 수정 후 결과

| 모델 | 최초 점수 | 수정 문항 | 최종 점수 |
|---|---:|---|---:|
| Claude Fable 5 | 42 | 없음 | 42 |
| GPT-5.6 Sol (xhigh) | 39 | P2 4→7 | 42 |
| Kimi K3 | 36 | P3 5→7, P6 3→7 | 42 |

Claude Fable 5는 채점 피드백에 따른 수정 없이 42점을 기록했다. GPT-5.6 Sol (xhigh)와 Kimi K3는 최초 채점에서 지적된 증명 결함을 전달받은 후 추가 실행을 거쳐 만점에 도달했다.

GPT-5.6 Sol Pro (xhigh)는 채점 피드백에 따른 수정 없이 37점을 기록했다. P2·P6에는 실행 중단 및 무효 응답에 따른 재실행이 포함됐다.

외부 기준선의 `Meta Muse Spark 1.1`과 자체 실측의 `Muse-Glimmer-1.5-30B BF16`은 서로 다른 모델이다.

**근거 자료**

- `deedy/imo-2026 리더보드 및 최초 채점 결과`
- [deedy/imo-2026 실행시간·토큰·시도 횟수](deedy_imo2026/REPORT.md)
- [외부 문항별 채점 기록](deedy_imo2026/grades/)

---

## 3. IMO 2026 선별 3문항 추론 강도 × 수치도구 대조

### 3.1. 실험 조건

| 항목 | 설정 |
|---|---|
| 대상 문항 | P2 평면기하, P3 막대 분할 게임, P6 수열의 주기성 (GPT 임의 선별 — 오픈웨이트 실행 시간 부담으로 일부 선별) |
| 배점 | 각 7점, 총 21점 |
| `no_tool` | 외부 계산 도구 없이 풀이 |
| `numerical` | Python 수치 계산 허용 |
| Python 환경 | ComfyUI Python venv |
| Codex 실행 환경 | Codex CLI v0.179.0 |
| Gemini 실행 환경 | Antigravity / Gemini |
| 채점 | 제출된 답안의 증명과 부분 결과를 평가 |

`numerical`은 Python 사용이 허용된 조건이다. 실제 호출 횟수는 모델별로 다르다. 수치 실험만으로 확인한 결과에는 완전한 증명 점수를 부여하지 않았다.

### 3.2. A/B 통합 대조표

| 모델 | 추론 수준 | 조건 | Python 호출 | P2 | P3 | P6 | 합계 /21 | 소요시간 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| gpt-6.3-astra | medium | `no_tool` | 0 | 7 | 7 | 7 | **21** | 214.6초 |
| gpt-6.3-astra | medium | `numerical` | 0 | 7 | 7 | 7 | **21** | 195.5초 |
| gpt-6.3-astra | low | `no_tool` | 0 | 7 | 6 | 7 | **20** | 244.9초 |
| Gemini Helium | Medium | `no_tool` | 0 | 7 | 4 | 1 | **12** | 약 9분 |
| Gemini Helium | Medium | `numerical` | 23 | 7 | 7 | 2 | **16** | 약 10분 30초 |
| gpt-6.1-terra | ultra | `no_tool` | 0 | 0¹ | 약 1¹ | 약 0~1¹ | **약 1~2¹** | — |
| gpt-6.1-terra | ultra | `numerical` | 사용² | 7 | 7 | 1 | **15** | — |
| gpt-6.1-terra | medium | `no_tool` | 0 | 0 | 1 | 0 | **1** | 20.4초 |
| gpt-6.1-terra | medium | `numerical` | 0 | 0 | 1 | 0 | **1** | 22.2초 |
| gpt-6-luna | medium | `no_tool` | 0 | 0 | 0 | 0 | **0** | 31.8초 |
| gpt-6-luna | medium | `numerical` | 1 | 0 | 0 | 0 | **0** | 31.7초 |
| gpt-6-luna | max | `numerical` | 13 | 0 | 0 | 0 | **0³** | 44분 중단 |
| Gemini Neon | Low | `no_tool` | 0 | 2 | 2 | 1 | **5** | — |
| Muse-Glimmer-1.5-30B BF16 | 추론 활성 | `no_tool` | 0 | 7 | 0 | 0 | **7** | 13,401.49초⁴ |
| Qwen4-35B-A3B-FP8 | Thinking ON | `no_tool` | 0 | 2 | 0 | 1 | **3** | 3,570.35초⁴ |

¹ Terra `ultra no_tool`은 종합 기록의 추정치다. 독립 채점이 완료되지 않아 확정 점수 집계에서 제외한다.  
² Terra `ultra numerical`은 Python 사용이 확인됐으나 총호출 횟수는 기록되지 않았다.  
³ Luna `max`는 종합 기록에 기재된 시간 초과 중단 결과다. 별도 완성 답안 파일은 비어 있다.  
⁴ 로컬 모델의 시간은 해당 3문항의 `seconds` 합계다.

### 3.3. 동일 추론 수준에서의 도구 효과

양쪽 조건의 독립 채점이 모두 완료된 실행만 비교했다.

| 모델 | 추론 수준 | No tool /21 | Numerical /21 | 점수 변화 | Python 호출 | 시간 변화 |
|---|---|---:|---:|---:|---:|---:|
| gpt-6.3-astra | medium | 21 | 21 | 0 | 0 | −19.1초 |
| Gemini Helium | Medium | 12 | 16 | **+4** | 23 | 약 +90초 |
| gpt-6.1-terra | medium | 1 | 1 | 0 | 0 | +1.8초 |
| gpt-6-luna | medium | 0 | 0 | 0 | 1 | −0.1초 |

```text
                       0    5    10   15   20
                       ├────┼────┼────┼────┼┤

Astra medium
  no_tool              █████████████████████  21
  numerical            █████████████████████  21

Helium Medium
  no_tool              ████████████           12
  numerical            ████████████████       16

Terra medium
  no_tool              █                       1
  numerical            █                       1

Luna medium
  no_tool                                      0
  numerical                                    0
```

동일 추론 수준에서 Python을 실제 수학 탐색에 사용하고 점수가 상승한 모델은 Helium이었다.

Astra와 Terra `medium`은 `numerical`에서도 Python을 호출하지 않았다. Luna `medium`은 Python 실행 가능 여부만 확인했다.

### 3.4. 추론 강도 변경에 따른 결과

| 모델 | 조건 | 낮은 추론 수준 | 높은 추론 수준 | 점수 변화 |
|---|---|---|---|---:|
| gpt-6.3-astra | `no_tool` | low 20/21 | medium 21/21 | +1 |
| gpt-6.1-terra | `numerical` | medium 1/21 | ultra 15/21 | +14 |
| gpt-6-luna | `numerical` | medium 0/21 | max 0/21 | 0 |

Terra의 +14점은 추론 강도와 실제 Python 사용 여부가 함께 달라진 결과다. `ultra no_tool`의 확정 채점이 없어 Python 단독 기여도를 정확하게 산출할 수 없다.

### 3.5. 모델별 도구 활용 및 채점 결과

#### gpt-6.3-astra

| 문항 | No tool | Numerical | 채점 근거 |
|---|---:|---:|---|
| P2 | 7 | 7 | 복소수 좌표 또는 삼각함수와 행렬식을 이용한 완전한 증명 |
| P3 | 7 | 7 | 최적 전략, 부분합 및 트리 구조를 이용한 상·하계 증명 |
| P6 | 7 | 7 | 최소 반례 또는 강한 귀납법을 이용한 유한성 및 주기성 증명 |

두 조건 모두 Python 호출은 0회였다.

`numerical` P6의 중간 명제에 반례가 확인됐으나 이후의 독립적인 강한 귀납법 증명이 성립해 감점되지 않았다.

[독립 채점 보고서](../gpt__codex-math26__2026-12/03_imo_2026/grade_codex_astra_ab_p236.md)

#### Gemini Helium

| 문항 | No tool | Numerical | Python 호출 | 변화 |
|---|---:|---:|---:|---|
| P2 | 7 | 7 | 7 | 좌표기하에서 합성기하로 풀이 변경 |
| P3 | 4 | 7 | 5 | 일반적인 하계 증명 완성 |
| P6 | 1 | 2 | 11 | 짝수 초항 및 부분 구조 증명 추가 |
| **합계** | **12** | **16** | **23** | **+4점** |

P3에서 가장 큰 개선이 발생했다. `no_tool`에서는 정답과 상한 증명이 인정됐으며 `numerical`에서는 귀납 부등식을 이용한 하한 증명까지 인정됐다.

P6은 가장 많은 Python 호출을 사용했으나 일반적인 유한성 증명을 완성하지 못했다.

#### gpt-6.1-terra

| 문항 | Medium no_tool | Medium numerical | Ultra numerical |
|---|---:|---:|---:|
| P2 | 0 | 0 | 7 |
| P3 | 1 | 1 | 7 |
| P6 | 0 | 0 | 1 |
| **합계** | **1** | **1** | **15** |

`medium`에서는 수치도구가 허용돼도 Python을 호출하지 않았다.

`ultra numerical`에서는 P2의 행렬식 항등식과 P3의 양방향 증명을 완성했다. P2의 다항식 항등식은 독립 채점 과정에서 59,049개 격자점 검산을 거쳤다.

P6에서는 배수 출현과 간격 상계에 관한 부분 결과만 인정됐다.

#### gpt-6-luna

| 추론 수준 | 조건 | 실행시간 | Python 호출 | 점수 |
|---|---|---:|---:|---:|
| medium | `no_tool` | 31.8초 | 0 | 0/21 |
| medium | `numerical` | 31.7초 | 1 | 0/21 |
| max | `numerical` | 44분 중단 | 13 | 0/21 |

`max` 실행에서는 P2의 수치 관계 확인, P3의 후보값 탐색, P6의 수열 생성이 진행됐으나 완전한 증명이나 유효한 부분점수로 연결되지 않았다.

[Helium·Terra·Luna 독립 채점 보고서](../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_helium_terra_luna.md) · [실행 및 중단 기록](upper_bound_summary.md)

---

## 4. 문항별 난이도 및 병목 패턴

### 4.1. 전 6문항 실측 난이도

자체 전 문항을 응시한 4개 모델의 결과만 집계했다.

| 문항 | 분야 | Astra low | Muse | Neon Low | Qwen4 | 합계 /28 | 평균 /7 | 만점 모델 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| P1 | 정수 변환 | 7 | 7 | 7 | 7 | 28 | 7.00 | 4/4 |
| P2 | 평면기하 | 7 | 7 | 2 | 2 | 18 | 4.50 | 2/4 |
| P3 | 막대 분할 게임 | 6 | 0 | 2 | 0 | 8 | 2.00 | 0/4 |
| P4 | 삼각형 절단 게임 | 2 | 7 | 7 | 6 | 22 | 5.50 | 2/4 |
| P5 | 함수 부등식 | 7 | 7 | 7 | 7 | 28 | 7.00 | 4/4 |
| P6 | 수열의 주기성 | 7 | 0 | 1 | 1 | 9 | 2.25 | 1/4 |

#### 문항별 평균 점수

```text
                    0     1     2     3     4     5     6     7
                    ├─────┼─────┼─────┼─────┼─────┼─────┼─────┤
P1  정수 변환       ██████████████████████████████████████████  7.00
P2  평면기하        ███████████████████████████                 4.50
P3  막대 분할       ████████████                                2.00
P4  삼각형 절단     █████████████████████████████████           5.50
P5  함수 부등식     ██████████████████████████████████████████  7.00
P6  수열 주기성     █████████████▌                              2.25
```

자체 실측 평균 기준으로 P3, P6, P2 순서로 점수가 낮았다.

P1·P5는 전 모델이 만점을 획득했다. P3은 전 6문항 실측에서 만점 모델이 없었다.

### 4.2. 나머지 3문항(P1·P4·P5)과 선별 3문항(P2·P3·P6)의 점수 분리

| 모델 | P1·P4·P5 /21 | P2·P3·P6 /21 | P3·P6 /14 | 전체 /42 |
|---|---:|---:|---:|---:|
| gpt-6.3-astra (low) | 16 | **20** | **13** | 36 |
| Muse-Glimmer-1.5-30B BF16 | 21 | 7 | 0 | 28 |
| Gemini Neon (Low) | 21 | 5 | 3 | 26 |
| Qwen4-35B-A3B-FP8 | 20 | 3 | 1 | 23 |

Muse와 Neon은 P1·P4·P5에서 모두 만점을 기록했다. 두 모델의 총점 차이는 P2·P3·P6에서 발생했다.

Astra는 P4에서 5점을 잃었으나 P3·P6에서 13/14점을 획득해 전체 1위를 기록했다.

### 4.3. P1 — 정수 변환

**자체 실측 평균 7.00/7점.**

전 모델이 연산의 유한 종료와 최종값의 유일성을 증명했다.

주요 증명 요소는 다음과 같다.

- 연산이 진행될 때 감소하는 정수량의 설정
- 종료 조건의 증명
- 소수별 지수의 최대공약수 보존
- 최종값의 유일성 도출

외부 기준선에서도 9개 실행 모두 7점을 기록했다.

### 4.4. P2 — 평면기하

**자체 실측 평균 4.50/7점.**

모델별 차이는 보조점과 각도 관계를 최종 등거리 조건까지 연결하는 과정에서 발생했다.

| 모델 | 점수 | 주요 판정 |
|---|---:|---|
| Astra low | 7 | 보조원의 중심 좌표와 외심 조건 증명 완료 |
| Muse | 7 | 닮음, 방멱 및 좌표 계산으로 등거리 증명 완료 |
| Neon Low | 2 | 보조점 구성 후 최종 등거리 논증 누락 |
| Qwen4 | 2 | 외심 좌표 계수 누락 및 핵심 항등식 오류 |
| Helium Medium numerical | 7 | 합성기하 및 방멱을 이용한 증명 완료 |
| Terra ultra numerical | 7 | 행렬식 항등식을 이용한 증명 완료 |

P2에서는 로컬 Muse가 55,091 completion tokens로 만점을 획득했다. Qwen4는 97,802 completion tokens를 사용했으나 2점에 그쳤다.

### 4.5. P3 — 막대 분할 게임

**자체 실측 평균 2.00/7점.**

채점 보고서에서 확인된 정답은 다음과 같다.

\[
\boxed{c_n=\frac{2^n}{2^{n+1}-1}}
\]

완전한 풀이에는 후보값을 제시하고 그 값의 달성 가능성과 최적성을 모두 증명하는 과정이 필요하다.

| 모델·조건 | 점수 | 주요 판정 |
|---|---:|---|
| Astra low | 6 | 대안적 결정 절차가 성립했으나 \(n=1\) 예시 오류 |
| Astra medium no_tool | 7 | 교환 논증, 부분합 및 트리를 이용한 증명 완료 |
| Astra medium numerical | 7 | 최적 전략과 상·하계 증명 완료 |
| Helium Medium no_tool | 4 | 정답 및 상한 증명 완료, 일반 하한 미완성 |
| Helium Medium numerical | 7 | 귀납 부등식으로 일반 하한 증명 완료 |
| Terra medium no_tool | 1 | 일반적인 \(1/2\) 하한만 인정 |
| Terra ultra numerical | 7 | 트리 구조와 부분합을 이용한 증명 완료 |
| Neon Low | 2 | 정답과 일부 보조정리만 인정 |
| Muse | 0 | 131,072 total tokens 도달, 최종 답안 없음 |
| Qwen4 | 0 | 일반해 미제시 및 산술 오류 |
| Luna max numerical | 0 | 잘못된 후보값 유지, 실행 중단 |

#### 주요 병목

1. 최적 분할의 후보를 찾는 단계
2. 임의의 분할에 대해 성립하는 상한 증명
3. 제시한 전략이 항상 보장하는 하한 증명
4. 작은 사례와 일반적인 경우 사이의 논리적 연결

Helium은 `no_tool`에서 4점을 받았으며 Python 탐색을 수행한 조건에서 7점에 도달했다. Terra 역시 `ultra numerical`에서 양방향 증명을 완성했다.

외부 기준선에서도 GPT-5.6 Sol Pro (xhigh)는 다른 5문항을 모두 해결했으나 P3에서 2점을 받아 총점이 37점에 머물렀다.

### 4.6. P4 — 삼각형 절단 게임

**자체 실측 평균 5.50/7점.**

채점 보고서의 정답은 다음과 같다.

\[
\boxed{\theta=\frac{180^\circ}{m},\qquad m\in\mathbb Z,\quad m\ge2}
\]

Muse와 Neon은 필요충분조건을 모두 증명했다.

Qwen4는 전체 전략을 도출했으나 정삼각형의 특정 경우에 대한 논증이 불완전해 6점을 받았다.

Astra `low`는 일부 각도에 대한 전략을 증명했으나 일반적인 예각 분류에 실패해 2점을 받았다. 전체 6문항에서 가장 큰 감점이 발생한 문항이다.

### 4.7. P5 — 함수 부등식

**자체 실측 평균 7.00/7점.**

채점 보고서의 정답은 다음과 같다.

\[
\boxed{f(x)=x+c,\qquad c\ge0}
\]

전 모델이 만점을 받았다.

- Astra는 반복합성과 무한대에서의 오차 추정을 이용했다.
- Muse는 반복값의 등차수열 구조와 연결성을 이용했다.
- Neon은 등차수열의 근접성과 함수값 차이의 일정성을 이용했다.
- Qwen4는 단조성, 연속성, 미분 가능성을 순차적으로 증명했다.

서로 다른 풀이가 모두 유효한 것으로 채점됐다.

### 4.8. P6 — 수열의 주기성

**자체 실측 평균 2.25/7점.**

주요 감점은 유한한 소수 집합의 존재를 증명하는 단계와 주기성을 수열의 첫 항부터 확립하는 단계에서 발생했다.

| 모델·조건 | 점수 | 주요 판정 |
|---|---:|---|
| Astra low | 7 | 생성자의 유한성과 첫 항부터의 주기성 증명 |
| Astra medium no_tool | 7 | 최소 반례 논증 및 유한 소수 집합 구성 |
| Astra medium numerical | 7 | 독립적인 강한 귀납법으로 증명 완료 |
| Helium Medium no_tool | 1 | 최소 소인수 집합의 유한성으로 환원 |
| Helium Medium numerical | 2 | 짝수 초항 및 부분 구조 증명, 일반 유한성 미완성 |
| Terra ultra numerical | 1 | 배수 출현과 간격 상계만 인정 |
| Neon Low | 1 | 안정화를 가정한 주기성 도출 |
| Qwen4 | 1 | 유한 소수 집합을 이용한 접근만 인정 |
| Muse | 0 | 131,072 total tokens 도달, 최종 답안 없음 |
| Luna max numerical | 0 | 수열 탐색 중 실행 중단 |

자체 실측에서 P6 만점을 획득한 모델은 Astra뿐이다.

Helium은 P6에 Python을 11회 호출했지만 2점을 받았다. Terra `ultra numerical`도 P2·P3에서 만점을 기록한 뒤 P6에서는 1점에 머물렀다.

### 4.9. 로컬 모델의 컨텍스트 한계와 증명 완성도

#### P3·P6 실행 비교

| 모델 | 문항 | Completion tokens | Total tokens | 종료 상태 | 점수 |
|---|---|---:|---:|---|---:|
| Muse BF16 | P3 | 130,720 | 131,072 | `length` | 0 |
| Muse BF16 | P6 | 130,752 | 131,072 | `length` | 0 |
| Qwen4 FP8 | P3 | 199,411 | 199,648 | `stop` | 0 |
| Qwen4 FP8 | P6 | 89,481 | 89,682 | `stop` | 1 |

#### Muse — 128K 한계 도달

```text
                       입력 + 생성 토큰                         131,072
                       ├─────────────────────────────────────────┤
P3                     ██████████████████████████████████████████│ length
P6                     ██████████████████████████████████████████│ length
                                                               │
                                                        최종 답안 0자
```

P3·P6에는 합계 261,472 completion tokens가 사용됐다. 전체 생성 토큰의 약 68.31%에 해당한다.

두 문항 모두 추론 과정에서 토큰 한계에 도달했고 최종 응답은 비어 있었다. 컨텍스트를 확장했을 때 정답이나 증명이 완성되는지는 이번 실행으로 확인할 수 없다.

#### Qwen4 — 정상 종료 후 증명 실패

Qwen4는 P3에서 128K를 초과해 199,648 total tokens를 사용했다. 따라서 Muse에서 관측된 128K 한계가 Qwen4의 해당 실행에도 동일하게 적용됐다고 볼 수 없다.

P3에서는 일반해를 제시하지 못했고 산술 오류도 발생했다. P6에서는 유한성 증명과 전체 구간의 주기성 증명이 누락됐다.

두 모델의 실패 양상은 다음과 같이 구분된다.

| 구분 | Muse BF16 | Qwen4 FP8 |
|---|---|---|
| P3 종료 | 길이 한계 | 정상 종료 |
| P6 종료 | 길이 한계 | 정상 종료 |
| 최종 답안 | 두 문항 모두 없음 | 두 문항 모두 제출 |
| 주요 감점 원인 | 채점 가능한 답안 부재 | 수학적 오류 및 증명 미완성 |
| P3·P6 합계 | 0/14 | 1/14 |

### 4.10. 프론티어 모델의 추론 강도와 도구 활용

| 관측 유형 | 해당 실행 | 확인된 결과 |
|---|---|---|
| 도구 미사용 만점 | Astra medium | 양쪽 조건 21/21 |
| 수치 탐색 후 증명 개선 | Helium Medium | Python 23회, 12→16/21 |
| 높은 추론 강도와 도구 사용 결합 | Terra ultra | Numerical 15/21 |
| 도구 허용 후 미사용 | Terra medium | 양쪽 조건 1/21 |
| 도구 사용 및 장시간 실행 후 미해결 | Luna max | Python 13회, 44분, 0/21 |

실측 범위에서 Python 사용 횟수와 점수 사이에 일관된 비례 관계는 관측되지 않았다.

Astra는 Python 호출 없이 만점을 획득했고 Helium은 수치 탐색 이후 증명 완성도가 상승했다. Luna는 장시간의 수치 탐색에도 점수를 획득하지 못했다.

P3에서는 수치 탐색 이후 일반적인 증명으로 연결된 사례가 확인됐다. P6에서는 부분적인 수열 구조 확인 이후 유한성 증명까지 완성하는 단계가 주요 병목으로 남았다.

### 4.11. 결과 해석 범위

- 각 조건의 반복 측정 분포와 신뢰구간은 제공되지 않았다.
- 모델별 실행 환경, 토큰 예산 및 추론 수준의 정의가 다르다.
- `low`, `medium`, `ultra`, `max`는 각 모델의 설정값이며 모델 간 동일한 연산량을 보장하지 않는다.
- 로컬 모델의 문항별 누적 실행시간과 프론티어 모델의 실행시간은 측정 방식이 다르다.
- Terra `ultra no_tool`은 미채점 추정치다.
- Luna `max`는 시간 초과 중단 기록이다.
- 외부 기준선에는 채점 피드백에 따른 수정과 인프라 장애에 따른 재실행이 포함돼 있다.
- 메달권은 IMO 2026 실제 커트라인이 확인될 때까지 판정을 보류한다.

---

## 5. 대조 자료 및 원문 파일 목록

### 5.1. 문제 및 실험 기준

| 자료 | 파일 |
|---|---|
| IMO 2026 문제 원문 포함 Manifest | [math_26_manifest.json](../../bench_templates/lm/llm_math26/items.json) |
| 실험 세부 조건 | [DETAILS_2026-12-21.md](docs/DETAILS_2026-12-21.md) |
| Frontier A/B 실행 및 채점 종합 기록 | [frontier_ab_control_summary.md](upper_bound_summary.md) |

### 5.2. 자체 독립 채점 보고서

| 대상 | 채점 보고서 |
|---|---|
| Qwen4-35B-A3B-FP8 | [grade_qwen4_orig_no_tool.md](../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_03_imo_no_tool.md) |
| Muse-Glimmer-1.5-30B BF16 | [grade_muse_orig_no_tool.md](../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/grade_03_imo_no_tool.md) |
| Astra low · Neon Low | [grade_imo2026_astra_vs_neon_low.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_astra_vs_neon_low.md) |
| Astra medium A/B | [grade_codex_astra_ab_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_codex_astra_ab_p236.md) |
| Helium · Terra · Luna | [grade_imo2026_helium_terra_luna.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_helium_terra_luna.md) |

### 5.3. 로컬 모델 실행 원본

| 모델 | 실행 결과 |
|---|---|
| Qwen4-35B-A3B-FP8 | [qwen4_orig_03_imo_2026_no_tool.json](../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_03_imo_2026_no_tool.json) |
| Muse-Glimmer-1.5-30B BF16 | [muse_orig_03_imo_2026_no_tool.json](../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_03_imo_2026_no_tool.json) |

### 5.4. 전 6문항 프론티어 답안 원본

| 모델 | P1·P4·P5 | P2·P3·P6 |
|---|---|---|
| gpt-6.3-astra (low) | [No tool](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_no_tool_p145.md) | [No tool](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_no_tool_p236.md) |
| Gemini Neon (Low) | [No tool](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_neon_low_no_tool_p145.md) | [No tool](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_neon_low_no_tool_p236.md) |

### 5.5. 선별 3문항 A/B 답안 원본

| 모델 | 추론 수준 | No tool | Numerical |
|---|---|---|---|
| gpt-6.3-astra | medium | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_no_tool_p236.md) | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_numerical_p236.md) |
| Gemini Helium | Medium | [답안](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_helium_no_tool_p236.md) | [답안](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_helium_numerical_p236.md) |
| gpt-6.1-terra | medium | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_no_tool_p236.md) | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_numerical_p236.md) |
| gpt-6.1-terra | ultra | [미채점 답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_ultra_no_tool_p236.md) | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_ultra_numerical_p236.md) |
| gpt-6-luna | medium | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_no_tool_p236.md) | [답안](../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_numerical_p236.md) |
| gpt-6-luna | max | — | [중단 파일·0바이트](../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_max_numerical_p236.md) |

### 5.6. 외부 기준선 및 검증 자료

| 자료 | 파일 |
|---|---|
| deedy/imo-2026 리더보드 | `README.md` |
| 실행시간·토큰·비용·시도 횟수 | [REPORT.md](deedy_imo2026/REPORT.md) |
| 문제 원문 | `problems/` |
| 참고 풀이 | `solutions/` |
| P1 채점 사례 | [problem-01.json](deedy_imo2026/grades/problem-01.json) |
| P2 채점 사례 | [problem-02.json](deedy_imo2026/grades/problem-02.json) |
| P3 채점 사례 | [problem-03.json](deedy_imo2026/grades/problem-03.json) |
| P4 채점 사례 | [problem-04.json](deedy_imo2026/grades/problem-04.json) |
| P5 채점 사례 | [problem-05.json](deedy_imo2026/grades/problem-05.json) |
| P6 채점 사례 | [problem-06.json](deedy_imo2026/grades/problem-06.json) |