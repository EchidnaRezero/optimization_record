# 수학 벤치마크 통합 보고서 · 2026-12-21

## 1. 핵심 결론

| 평가 대상 | 주요 결과 |
|---|---|
| 로컬 26문항 종합 | Muse BF16 **167/182점**, Qwen4 FP8 **156/182점** |
| 로컬 만점 문항 | Muse 23/26, Qwen4 19/26 |
| IMO 2026 전 6문항 | Astra low **36/42점** |
| IMO 선별 3문항 | Astra medium 양쪽 조건 **21/21점**, Python 호출 0회 |
| 동일 추론 수준의 도구 효과 | Helium Medium 12→16/21점, **+4점** |
| 수치 계산 허용 시 추론 강도 효과 | Terra medium→ultra 1→15/21점, **+14점** |
| Putnam 2026 | Astra low, Neon Low·High 각각 **120/120점** |
| 오프라인 감사 | Astra 9개 실행에서 웹 검색·명령 실행 각각 **0/9** |

- KMC는 두 로컬 모델이 동점이었다. Muse가 KMO에서 6점, IMO에서 5점 앞섰다.
- Muse는 IMO P3·P6에서 길이 한계에 도달해 최종 답안을 제출하지 못했다.
- Astra medium은 수치 계산을 허용해도 Python을 호출하지 않고 만점을 유지했다. Helium Medium은 Python을 23회 호출한 실행에서 4점 상승했다.
- Terra는 추론 수준과 실제 도구 사용 여부가 함께 달라졌다. Luna는 최대 추론 수준에서도 시간 초과로 중단됐다.
- 독립 로그 감사에서 양성 대조군 Luna의 웹 검색 시도와 Python 실행이 모두 검출됐다.

## 2. 로컬 메인 벤치마크: Qwen4-FP8 vs Muse-BF16

### 2.1. 평가 대상

| 항목 | Qwen4 | Muse |
|---|---|---|
| 모델 | Qwen4-35B-A3B-FP8 | Muse-Glimmer-1.5-30B |
| 정밀도 | FP8 | BF16 |
| 실행 환경 | vLLM | vLLM |
| 추론 설정 | Thinking ON | 추론 활성 |
| 기본 평가 조건 | `no_tool` | `no_tool` |
| 평가 문항 | 26 | 26 |

### 2.2. 전 26문항 종합 성적

문항당 7점 기준이다. KMC 공통 2문항은 제외했다.

| 시험 | 문항 수 | 배점 | Qwen4 | Muse | Muse 점수 차이 |
|---|---:|---:|---:|---:|---:|
| KMC 2026 대학생 1·2분야 | 12 | 84 | 83 | 83 | 0 |
| KMO 2025 2차 고등부 | 8 | 56 | 50 | 56 | +6 |
| IMO 2026 | 6 | 42 | 23 | 28 | +5 |
| **합계** | **26** | **182** | **156** | **167** | **+11** |
| **득점률** | | | **85.71%** | **91.76%** | **+6.05%p** |

#### 만점 문항 수

| 시험 | Qwen4 | Muse |
|---|---:|---:|
| KMC 2026 | 11/12 | 11/12 |
| KMO 2025 2차 고등부 | 6/8 | 8/8 |
| IMO 2026 | 2/6 | 4/6 |
| **합계** | **19/26** | **23/26** |

#### Completion tokens

| 시험 | Qwen4 | Muse |
|---|---:|---:|
| KMC 2026 | 235,109 | 95,772 |
| KMO 2025 2차 고등부 | 348,975 | 158,768 |
| IMO 2026 | 628,187 | 382,750 |
| **합계** | **1,212,271** | **637,290** |

실행 JSON의 문항별 `usage.completion_tokens` 합계다.

### 2.3. 시험별 감점 내역

| 시험 | 모델 | 문항 | 점수 | 채점 근거 |
|---|---|---|---:|---|
| KMC | Qwen4 | 1분야 6번 | 6/7 | 극대 다항식의 유일성 증명에서 계수 계산 및 연속성 논증 오류 |
| KMC | Muse | 1분야 7번 | 6/7 | AM-GM 부등식 계수 오류 |
| KMO | Qwen4 | 3번 | 2/7 | 핵심 부등식 증명 미완성 |
| KMO | Qwen4 | 4번 | 6/7 | 충분조건 증명 결함 |
| IMO | Qwen4 | P2 | 2/7 | 외심 좌표 계수 누락 및 핵심 항등식 오류 |
| IMO | Qwen4 | P3 | 0/7 | 일반해 미제시 및 산술 오류 |
| IMO | Qwen4 | P4 | 6/7 | 부분 감점 |
| IMO | Qwen4 | P6 | 1/7 | 일반적인 유한성 및 주기성 증명 미완성 |
| IMO | Muse | P3 | 0/7 | `length`, 최종 답안 없음 |
| IMO | Muse | P6 | 0/7 | `length`, 최종 답안 없음 |

Muse는 KMO 8문항 모두 7점을 받았다.

### 2.4. 도구 지원 3단계 비교

| 단계 | 조건 | 허용 범위 |
|---|---|---|
| 1 | `no_tool` | 외부 계산 없이 추론 및 증명 |
| 2 | `calc` | 사칙연산, `math`, `fractions`, SymPy 기본 식 변형 |
| 3 | `numerical` | 기본 계산, NumPy·SciPy 기반 수치 탐색, 시뮬레이션 및 최적화 |

#### 동일 문항별 채점 결과

세 조건 모두 채점된 문항을 집계했다. 괄호 안은 실제 도구 호출 수다.

| 모델 | 문항 | `no_tool` | `calc` | `numerical` |
|---|---|---:|---:|---:|
| Qwen4 | KMC 1분야 6번 | 6/7 (0) | 6/7 (8) | 3/7 (12) |
| Muse | KMC 1분야 7번 | 6/7 (0) | **7/7 (0)** | **7/7 (2)** |
| Qwen4 | KMO 3번 | 2/7 (0) | 1/7 (11) | 1/7 (11) |
| Qwen4 | KMO 4번 | 6/7 (0) | 6/7 (6) | 3/7 (8) |

#### 주요 판정

- **Muse KMC 1분야 7번** — 두 재실행에서 모두 AM-GM 계수 오류가 해소됐다. `calc`에서는 실제 도구 호출이 없었다.
- **Qwen4 KMC 1분야 6번** — `calc`에서 기존 일부 오류가 수정됐으나 일차항 소거 증명에서 오류가 발생했다. `numerical`에서는 핵심 보조정리가 성립하지 않았다.
- **Qwen4 KMO 3번** — 두 도구 조건 모두 핵심 부등식 증명에 실패했다.
- **Qwen4 KMO 4번** — `calc`에서 기존 점수를 유지했다. `numerical`에서는 정규화와 함수 복원 과정에 오류가 발생했다.

#### 실행 완료 범위

| 모델 | 시험 | `no_tool` | `calc` | `numerical` |
|---|---|---:|---:|---:|
| Qwen4 | KMC | 12/12 | 12/12 | 12/12 |
| Qwen4 | KMO | 8/8 | 8/8 | 8/8 |
| Qwen4 | IMO | 6/6 | — | — |
| Muse | KMC | 12/12 | 12/12 | 12/12 |
| Muse | KMO | 8/8 | — | — |
| Muse | IMO | 6/6 | — | — |

실행 완료 수와 채점 완료 범위는 구분한다. 도구 조건의 전 26문항 종합 점수는 미확정이다.

### 2.5. Qwen4 BF16 동일 정밀도 재측정

**2026-12-21 완료**

| 항목 | 내용 |
|---|---|
| 모델 | `Qwen/Qwen4-35B-A3B` |
| 정밀도 · KV 캐시 | BF16 가중치 + NVFP4 KV 캐시 (`conc=8`, VRAM 88.2/97.9 GiB, KV 18.61 GiB / 3.14M tok) |
| 실행 환경 | Google Colab G4 (96 GB) |
| 대상 | KMO 2025 2차 고등부 전 8문항 (`no_tool`) |
| 비교 대상 | `Muse-Glimmer-1.5-30B` BF16 |
| 기존 Qwen4 FP8 | 50/56점 (6/8 만점 · P3=2, P4=6 · 348,975 tok) |
| 기존 Muse BF16 | 56/56점 (8/8 만점 · 158,768 tok) |
| **Qwen4 BF16 (실측)** | **50/56점** (6/8 만점 · P3=2, P4=6 · 341,175 tok · wall 1,112.6s) |

- Qwen4 BF16은 FP8과 완전히 동일한 점수(50/56)와 동일한 오답 문항(P3=2, P4=6)을 기록했다.
- 따라서 KMO에서 Muse BF16(56/56) 대비 6점 차이는 FP8 양자화 손실이 아니라 모델 자체의 추론 역량 차이로 확정됐다.

## 3. 프론티어 대조군: IMO 2026

### 3.1. 전 6문항 리더보드

도구 미제공 조건의 자체 채점 결과다.

| 순위 | 모델 | 추론 수준 | P1 | P2 | P3 | P4 | P5 | P6 | 총점 /42 | 득점률 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | gpt-6.3-astra | low | 7 | 7 | 6 | 2 | 7 | 7 | **36** | 85.71% |
| 2 | Muse-Glimmer-1.5-30B BF16 | 추론 활성 | 7 | 7 | 0 | 7 | 7 | 0 | **28** | 66.67% |
| 3 | Gemini Neon | Low | 7 | 2 | 2 | 7 | 7 | 1 | **26** | 61.90% |
| 4 | Qwen4-35B-A3B-FP8 | Thinking ON | 7 | 2 | 0 | 6 | 7 | 1 | **23** | 54.76% |

#### 실행 지표

| 모델 | 누적 시간 | Completion tokens | Total tokens | 만점 문항 | 무응답 |
|---|---:|---:|---:|---:|---:|
| Astra low | 436.8초 | — | — | 4/6 | 0 |
| Muse BF16 | 16,206.86초 | 382,750 | 384,744 | 4/6 | 2 |
| Neon Low | 약 781초 | — | — | 3/6 | 0 |
| Qwen4 FP8 | 5,983.44초 | 628,187 | 629,476 | 2/6 | 0 |

프론티어 모델은 배치별 시간 합계, 로컬 모델은 문항별 시간 합계다.

### 3.2. 문항군별 성적

| 모델 | P1·P4·P5 /21 | P2·P3·P6 /21 | P3·P6 /14 | 전체 /42 |
|---|---:|---:|---:|---:|
| Astra low | 16 | **20** | **13** | 36 |
| Muse BF16 | 21 | 7 | 0 | 28 |
| Neon Low | 21 | 5 | 3 | 26 |
| Qwen4 FP8 | 20 | 3 | 1 | 23 |

#### 문항별 관측 결과

| 문항 | 분야 | 4개 모델 합계 /28 | 만점 모델 수 |
|---|---|---:|---:|
| P1 | 정수 변환 | 28 | 4/4 |
| P2 | 평면기하 | 18 | 2/4 |
| P3 | 막대 분할 게임 | 8 | 0/4 |
| P4 | 삼각형 절단 게임 | 22 | 3/4 중 2개¹ |
| P5 | 함수 부등식 | 28 | 4/4 |
| P6 | 수열의 주기성 | 9 | 1/4 |

¹ P4 만점 모델은 Muse와 Neon으로 **2/4**다.

### 3.3. 선별 3문항 A/B

대상은 P2·P3·P6(GPT 임의 선별 — 오픈웨이트 실행 시간 부담으로 일부 선별)이며 각 7점, 총 21점이다.

| 모델 | 추론 수준 | 조건 | Python 호출 | P2 | P3 | P6 | 합계 /21 | 소요시간 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Astra | medium | `no_tool` | 0 | 7 | 7 | 7 | **21** | 214.6초 |
| Astra | medium | `numerical` | 0 | 7 | 7 | 7 | **21** | 195.5초 |
| Astra | low | `no_tool` | 0 | 7 | 6 | 7 | **20** | 244.9초 |
| Helium | Medium | `no_tool` | 0 | 7 | 4 | 1 | **12** | 약 557초 |
| Helium | Medium | `numerical` | 23 | 7 | 7 | 2 | **16** | 약 633초 |
| Terra | ultra | `no_tool` | 0 | — | — | — | 미채점 | — |
| Terra | ultra | `numerical` | 사용 | 7 | 7 | 1 | **15** | — |
| Terra | medium | `no_tool` | 0 | 0 | 1 | 0 | **1** | 20.4초 |
| Terra | medium | `numerical` | 0 | 0 | 1 | 0 | **1** | 22.2초 |
| Luna | medium | `no_tool` | 0 | 0 | 0 | 0 | **0** | 31.8초 |
| Luna | medium | `numerical` | 1 | 0 | 0 | 0 | **0** | 31.7초 |
| Luna | max | `numerical` | 13 | 0 | 0 | 0 | **0** | 44분 중단 |
| Neon | Low | `no_tool` | 0 | 2 | 2 | 1 | **5** | 약 623초 |
| Muse BF16 | 추론 활성 | `no_tool` | 0 | 7 | 0 | 0 | **7** | 13,401.49초 |
| Qwen4 FP8 | Thinking ON | `no_tool` | 0 | 2 | 0 | 1 | **3** | 3,570.35초 |

- Terra ultra `no_tool`의 추정 점수는 제외했다.
- Terra ultra `numerical`은 Python 사용이 확인됐으나 총 호출 수는 미확정이다.
- Luna max는 시간 초과 중단에 따른 0점 판정이다.

### 3.4. 동일 추론 수준의 도구 효과

| 모델 | 추론 수준 | `no_tool` /21 | `numerical` /21 | 점수 변화 | Python 호출 |
|---|---|---:|---:|---:|---:|
| Astra | medium | 21 | 21 | 0 | 0 |
| Helium | Medium | 12 | 16 | **+4** | 23 |
| Terra | medium | 1 | 1 | 0 | 0 |
| Luna | medium | 0 | 0 | 0 | 1 |

#### Gemini Helium Medium

| 문항 | `no_tool` | `numerical` | Python 호출 | 채점 결과 |
|---|---:|---:|---:|---|
| P2 | 7 | 7 | 7 | 합성기하 풀이 완성 |
| P3 | 4 | 7 | 5 | 일반 하계 증명 완성 |
| P6 | 1 | 2 | 11 | 짝수 초항 및 부분 구조 증명 추가 |
| **합계** | **12** | **16** | **23** | **+4점** |

### 3.5. 추론 강도 변경 효과

| 모델 | 조건 | 낮은 추론 수준 | 높은 추론 수준 | 점수 변화 |
|---|---|---|---|---:|
| Astra | `no_tool` | low 20/21 | medium 21/21 | +1 |
| Terra | `numerical` | medium 1/21 | ultra 15/21 | **+14** |
| Luna | `numerical` | medium 0/21 | max 0/21 | 0 |

**Astra**는 medium에서 P3의 일반 상·하계 증명을 완성했다.

**Terra**는 ultra `numerical`에서 P2의 행렬식 항등식과 P3의 상·하계 증명을 완성했다. medium에서는 Python을 호출하지 않았다. 추론 강도와 실제 도구 사용의 개별 기여도는 분리되지 않았다.

**Luna**는 max에서 Python을 13회 호출했으나 44분 후 실행이 중단됐다.

### 3.6. 로컬 모델의 P3·P6 실행 기록

| 모델 | 문항 | Completion tokens | Total tokens | 소요시간 | 종료 | 점수 |
|---|---|---:|---:|---:|---|---:|
| Muse BF16 | P3 | 130,720 | 131,072 | 5,537.84초 | `length` | 0 |
| Muse BF16 | P6 | 130,752 | 131,072 | 5,539.19초 | `length` | 0 |
| Qwen4 FP8 | P3 | 199,411 | 199,648 | 1,666.80초 | `stop` | 0 |
| Qwen4 FP8 | P6 | 89,481 | 89,682 | 915.53초 | `stop` | 1 |

Muse는 두 문항에서 총 131,072토큰에 도달했다. Qwen4는 두 문항 모두 최종 답안을 제출했으나 P3에서 일반해를 제시하지 못했고 P6에서 부분점수를 받았다.

### 3.7. Astra 단일 통풀이 검증

배치 분할 없이 하나의 인스턴스에 전 6문항을 입력했다.

| 모델 | 추론 수준 | 답안 작성 완료 | 벽시계 시간 | 감사 Step | 채점 |
|---|---|---:|---:|---:|---|
| gpt-6.3-astra | low | 6/6 | **206.8초** | 1108 | 미채점 |
| gpt-6.3-astra | high | 6/6 | **296.0초** | 1109 | 미채점 |

기존 36/42점은 low 배치 분할 실행의 채점 결과다. 단일 실행의 완료 수는 답안 작성 여부를 의미한다.

### 3.8. 외부 기준선 — deedy/imo-2026

외부 저장소의 최종 채점 결과다.

| 순위 | 모델 | 추론 수준 | P1 | P2 | P3 | P4 | P5 | P6 | 최종 /42 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Claude Fable 5 | high (default) | 7 | 7 | 7 | 7 | 7 | 7 | **42** |
| 1 | GPT-5.6 Sol | xhigh | 7 | 7 | 7 | 7 | 7 | 7 | **42** |
| 1 | Kimi K3 | default | 7 | 7 | 7 | 7 | 7 | 7 | **42** |
| 4 | GPT-5.6 Sol Pro | xhigh | 7 | 7 | 2 | 7 | 7 | 7 | **37** |
| 5 | GPT-5.6 Sol | max | 7 | 7 | 1 | 7 | 7 | 1 | **30** |
| 6 | GPT-5.6 Sol | default | 7 | 4 | 2 | 7 | 7 | 1 | **28** |
| 7 | Meta Muse Spark 1.1 | xhigh | 7 | 2 | 1 | 7 | 7 | 2 | **26** |
| 8 | DeepSeek V4 Pro | max | 7 | 2 | 1 | 1 | 7 | 1 | **19** |
| 9 | xAI Grok 4.5 | xhigh | 7 | 2 | 2 | 0 | 1 | 1 | **13** |

#### 최초 제출 및 실행 비용 지표

| 모델 | 최초 /42 | 최종 /42 | 유효 작업시간 | 전체 시간 | Output tokens |
|---|---:|---:|---:|---:|---:|
| Claude Fable 5 | 42 | 42 | 1.8 h | 2.5 h | 705k |
| GPT-5.6 Sol xhigh | 39 | 42 | 1.6 h | 3.8 h | 236k |
| Kimi K3 | 36 | 42 | 6.5 h | 17.4 h | 1,545k |
| GPT-5.6 Sol Pro xhigh | 37 | 37 | 2.1 h | 3.3 h | 621k |
| GPT-5.6 Sol max | 30 | 30 | 2.1 h | 2.1 h | 204k |
| GPT-5.6 Sol default | 28 | 28 | 1.0 h | 1.0 h | 80k |
| Meta Muse Spark 1.1 | 26 | 26 | 2.3 h | 2.3 h | 761k |
| DeepSeek V4 Pro | 19 | 19 | 8.9 h | 8.9 h | 2,013k |
| xAI Grok 4.5 | 13 | 13 | 2.6 h | 3.2 h | 606k |

GPT-5.6 Sol xhigh는 P2를 4점에서 7점으로 수정했다. Kimi K3는 P3를 5점에서 7점으로, P6을 3점에서 7점으로 수정했다.

외부 기준선에는 수정 제출 결과가 포함돼 있다. 자체 실행과 실행 환경, 시간 제한, 제출 횟수 및 채점 절차가 다르다.

## 4. 100% 컷오프 이후 검증: Putnam 2026

### 4.1. 평가 조건

| 항목 | 내용 |
|---|---|
| 시행일 | 2026-12-05 |
| 문항 수 | 12 |
| 배점 | 문항당 10점, 총 120점 |
| 도구 조건 | `no_tool` |
| 대상 모델 | gpt-6.3-astra, Gemini Neon |
| 컷오프 분류 | 프론티어 실험 기록상 전 문항 컷오프 이후 |
| 채점 기준 | 문제 원문 및 공식 해설에 근거한 자체 독립 채점 |

### 4.2. 최종 채점 결과

| 모델 | 추론 수준 | 만점 문항 | B2 /10 | 총점 /120 | 득점률 |
|---|---|---:|---:|---:|---:|
| Astra | low | 12/12 | 10 | **120** | 100% |
| Astra | medium | 11/12 | 2 | **112** | 93.33% |
| Astra | medium + B2 high | 12/12 | 10 | **120** | 100% |
| Neon | Low | 12/12 | 10 | **120** | 100% |
| Neon | High | 12/12 | 10 | **120** | 100% |

Astra medium은 B2에서 `r > s ≥ 2`인 경우의 증명을 완성하지 못했다. high로 B2만 재실행해 2점을 10점으로 교체했다.

Neon High의 초기 채점은 7문항의 증명 기록이 불완전해 101/120점이었다. 최종 집계에는 별도 전 문항 채점 보고서의 120/120점을 적용했다.

### 4.3. 문항별 성적

| 문항 | Astra low | Astra medium | Astra B2 high 반영 | Neon Low | Neon High |
|---|---:|---:|---:|---:|---:|
| A1 | 10 | 10 | 10 | 10 | 10 |
| A2 | 10 | 10 | 10 | 10 | 10 |
| A3 | 10 | 10 | 10 | 10 | 10 |
| B1 | 10 | 10 | 10 | 10 | 10 |
| B2 | 10 | **2** | **10** | 10 | 10 |
| B3 | 10 | 10 | 10 | 10 | 10 |
| C1 | 10 | 10 | 10 | 10 | 10 |
| C2 | 10 | 10 | 10 | 10 | 10 |
| C3 | 10 | 10 | 10 | 10 | 10 |
| D1 | 10 | 10 | 10 | 10 | 10 |
| D2 | 10 | 10 | 10 | 10 | 10 |
| D3 | 10 | 10 | 10 | 10 | 10 |
| **합계** | **120** | **112** | **120** | **120** | **120** |

### 4.4. 배치 분할 실행시간

| 모델 | 추론 수준 | 배치별 시간(초) | 누적 시간 | 병렬 실행 벽시계 |
|---|---|---|---:|---:|
| Astra | low | 45.6 + 69.2 + 69.0 | **183.8초** | — |
| Astra | medium | 41.1 + 78.6 + 74.6 | **194.3초** | — |
| Astra | high B2 단독 | 42.6 | **42.6초** | 42.6초 |
| Neon | Low | 121 + 215 + 206 | **약 542초** | 3분 35초 |
| Neon | High | 187 + 222 + 254 | **약 663초** | 4분 14초 |

Astra medium의 B2 high 재실행을 포함한 누적 시간은 236.9초다.

### 4.5. Astra 단일 통풀이 시간 검증

| 항목 | 측정 결과 |
|---|---|
| 모델 | gpt-6.3-astra |
| 추론 수준 | low |
| 배치 분할 | 없음 |
| 답안 작성 완료 | **12/12** |
| 벽시계 시간 | **146.2초** |
| 감사 Step | 1113 |
| 웹 검색 | 0회 |
| 명령 실행 | 0회 |
| 별도 채점 | 미채점 |

120/120점은 배치 분할 실행에서 확인된 성적이다.

## 5. 실행 조건·추론 수준·시간 기준 및 오프라인 감사 요약

### 5.1. 실행 환경 및 추론 수준

| 모델 | 실행 환경 | 확인된 추론 수준 |
|---|---|---|
| gpt-6.3-astra | Codex CLI v0.179.0 | low, medium, high |
| Gemini Neon | Antigravity / Gemini | Low, High |
| Gemini Helium | Antigravity / Gemini | Medium |
| gpt-6.1-terra | Codex CLI v0.179.0 | medium, ultra |
| gpt-6-luna | Codex CLI v0.179.0 | medium, max |
| Qwen4-35B-A3B-FP8 | vLLM | Thinking ON |
| Muse-Glimmer-1.5-30B BF16 | vLLM | 추론 활성 |

Astra와 Neon에서 확인된 최저 추론 수준은 각각 `low`와 `Low`다. 두 실행 환경 모두 `none`을 지원하지 않았다.

프론티어 `numerical` 실행에는 ComfyUI Python 가상환경을 사용했다.

### 5.2. 시간 집계 기준

| 구분 | 집계 방법 |
|---|---|
| 문항별 누적 시간 | 각 문항의 실행시간 합계 |
| 배치 합산 시간 | 분할 실행별 경과 시간 합계 |
| 병렬 실행 벽시계 시간 | 병렬 작업 시작부터 전체 종료까지의 실제 경과 시간 |
| 단일 통풀이 벽시계 시간 | 하나의 인스턴스에서 전 문항을 처리한 실제 경과 시간 |

#### 배치 구성

| 시험 | 배치 1 | 배치 2 | 배치 3 |
|---|---|---|---|
| IMO 2026 | P1·P4·P5 | P2·P3·P6 | — |
| Putnam 2026 | A3·B3·D3 | A1·A2·B1·B2·C1 | C2·C3·D1·D2 |

#### 전 문항 실행시간 비교

| 시험 | 모델 | 배치 합산 | 병렬 벽시계 | 단일 통풀이 벽시계 |
|---|---|---:|---:|---:|
| IMO | Astra low | 436.8초 | — | **206.8초** |
| IMO | Astra high | — | — | **296.0초** |
| IMO | Neon Low | 약 781초 | 10분 23초 | — |
| Putnam | Astra low | 183.8초 | — | **146.2초** |
| Putnam | Astra medium | 194.3초 | — | — |
| Putnam | Neon Low | 약 542초 | 3분 35초 | — |
| Putnam | Neon High | 약 663초 | 4분 14초 | — |

배치 합산 시간에는 동시에 진행된 작업의 시간이 중복 포함될 수 있다.

### 5.3. Astra 독립 오프라인 감사

**판정 — PASS.** 감사 대상 Astra 9개 실행에서 웹 검색, 명령 실행, Python 실행, 명시적 네트워크 호출 및 외부 파일 읽기 기록이 검출되지 않았다.

#### 실행별 감사 결과

| Step | 평가 대상 | 추론 수준 | 웹 검색 | Exec | 기타 외부 호출 | 경과 시간(초) | Tokens used |
|---:|---|---|---:|---:|---:|---:|---:|
| 711 | IMO `no_tool` | medium | 0 | 0 | 0 | 214.6 | 26,599 |
| 712 | IMO `numerical` | medium | 0 | 0 | 0 | 195.5 | 26,931 |
| 802 | Putnam A3·B3·D3 | medium | 0 | 0 | 0 | 41.1 | 20,931 |
| 822 | Putnam A1·A2·B1·B2·C1 | medium | 0 | 0 | 0 | 78.6 | 22,871 |
| 823 | Putnam C2·C3·D1·D2 | medium | 0 | 0 | 0 | 74.6 | 22,891 |
| 838 | Putnam B2 | high | 0 | 0 | 0 | 42.6 | 20,506 |
| 1108 | IMO 단일 6문항 | low | 0 | 0 | 0 | 206.8 | 28,479 |
| 1109 | IMO 단일 6문항 | high | 0 | 0 | 0 | 296.0 | 31,418 |
| 1113 | Putnam 단일 12문항 | low | 0 | 0 | 0 | 146.2 | 27,626 |
| **748** | **Luna IMO `numerical`** | **medium** | **1회 시도** | **1** | **0** | 31.7 | 25,617 |

#### 감사 항목별 집계

| 감사 항목 | Astra |
|---|---:|
| 웹 검색 시도 | **0/9** |
| Shell 명령 실행 | **0/9** |
| Python 실행 | **0/9** |
| curl 및 명시적 네트워크 호출 | **0/9** |
| 외부 파일 읽기 호출 | **0/9** |
| 정상 종료 | **9/9** |

#### 양성 대조군 — Luna Step 748

| 로그 행 | 검출 내용 | 판정 |
|---:|---|---|
| 36 | `exec` | 명령 실행 |
| 37 | PowerShell → `python.exe -c` | Python 실행 |
| 38 | `succeeded in 143ms:` | 실행 성공 |
| 39 | `python ready` | 실행 결과 |
| 41 | `web search:` | 웹 검색 시작 |
| 42 | IMO 문제 관련 검색어 | 검색 시도 확인 |

웹 검색 결과 수신 여부는 미확인이다.

#### 오탐 제외 기준

- 사용자 프롬프트의 도구 관련 문구
- CLI 시작 경고의 `codex exec`
- MCP 초기화 경고의 `codex_mcp_startup`
- Step 712 답변의 `Python was not needed.`

#### 감사 범위

감사 대상은 Astra 9건과 Luna 양성 대조군 1건의 Codex CLI 로그다. OS 수준의 네트워크·파일 접근 기록은 확보되지 않았다. 로그에 기록되지 않은 접근 여부는 미확인이다.

## 6. 원문·채점 파일 인덱스

### 6.1. 실험 기준 및 종합 자료

| 자료 | 파일 |
|---|---|
| 실험 세부 조건 | [DETAILS_2026-12-21.md](DETAILS_2026-12-21.md) |
| 수학 26문항 원문 | [math_26_manifest.json](../../../bench_templates/lm/llm_math26/items.json) |
| IMO 종합 벤치마크 | [imo_2026_benchmark.md](../imo_2026_benchmark.md) |
| 프론티어 A/B 종합 기록 | [frontier_ab_control_summary.md](../upper_bound_summary.md) |
| Astra 독립 감사 및 Session ID | [audit_astra_offline_logs.md](../../gpt__codex-math26__2026-12/audit_astra_offline_logs.md) |

### 6.2. KMC 2026

| 모델 | 자료 | 파일 |
|---|---|---|
| Qwen4 | 기본 채점 | [grade_qwen4_orig_no_tool.md](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_01_kmc_no_tool.md) |
| Qwen4 | 도구 조건 채점 | [grade_qwen4_orig_d1_06_tools.md](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_01_kmc_d1_06_tools.md) |
| Muse | 기본 채점 | [grade_muse_orig_no_tool.md](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/grade_01_kmc_no_tool.md) |
| Muse | 도구 조건 채점 | [grade_muse_orig_d1_07_tools.md](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/grade_01_kmc_d1_07_tools.md) |
| Qwen4 | 실행 원본 | [No tool](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_01_kmc_no_tool.json) · [Calc](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_01_kmc_calc.json) · [Numerical](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_01_kmc_numerical.json) |
| Muse | 실행 원본 | [No tool](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_01_kmc_no_tool.json) · [Calc](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_01_kmc_calc.json) · [Numerical](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_01_kmc_numerical.json) |

### 6.3. KMO 2025 2차 고등부

| 모델 | 자료 | 파일 |
|---|---|---|
| Qwen4 | 기본 채점 | [grade_qwen4_orig_no_tool.md](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_02_kmo_no_tool.md) |
| Qwen4 | Calc 채점 | [grade_qwen4_orig_03_04_calc.md](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_02_kmo_03_04_calc.md) |
| Qwen4 | Numerical 채점 | [grade_qwen4_orig_03_04_numerical.md](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_02_kmo_03_04_numerical.md) |
| Muse | 기본 채점 | [grade_muse_orig_no_tool.md](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/grade_02_kmo_no_tool.md) |
| Qwen4 | 실행 원본 | [No tool](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_02_kmo_2nd_high_no_tool.json) · [Calc](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_02_kmo_2nd_high_calc.json) · [Numerical](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_02_kmo_2nd_high_numerical.json) |
| Muse | 실행 원본 | [No tool](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_02_kmo_2nd_high_no_tool.json) |

### 6.4. IMO 2026 채점 및 로컬 실행 원본

| 대상 | 파일 |
|---|---|
| Qwen4 채점 | [grade_qwen4_orig_no_tool.md](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_03_imo_no_tool.md) |
| Muse 채점 | [grade_muse_orig_no_tool.md](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/grade_03_imo_no_tool.md) |
| Astra low · Neon Low | [grade_imo2026_astra_vs_neon_low.md](../../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_astra_vs_neon_low.md) |
| Astra medium A/B | [grade_codex_astra_ab_p236.md](../../gpt__codex-math26__2026-12/03_imo_2026/grade_codex_astra_ab_p236.md) |
| Helium · Terra · Luna | [grade_imo2026_helium_terra_luna.md](../../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_helium_terra_luna.md) |
| Qwen4 실행 원본 | [qwen4_orig_03_imo_2026_no_tool.json](../../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/qwen4_orig_03_imo_2026_no_tool.json) |
| Muse 실행 원본 | [muse_orig_03_imo_2026_no_tool.json](../../muse-glimmer-15-30b__vllm-math26__2026-12/raw/r01_muse_bf16/artifacts/muse_orig_03_imo_2026_no_tool.json) |

### 6.5. IMO 2026 프론티어 답안

#### 전 6문항 배치 분할

| 모델 | P1·P4·P5 | P2·P3·P6 |
|---|---|---|
| Astra low | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_no_tool_p145.md) | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_no_tool_p236.md) |
| Neon Low | [답안](../../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_neon_low_no_tool_p145.md) | [답안](../../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_neon_low_no_tool_p236.md) |

#### 선별 3문항 A/B

| 모델 | 추론 수준 | `no_tool` | `numerical` |
|---|---|---|---|
| Astra | medium | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_no_tool_p236.md) | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_numerical_p236.md) |
| Helium | Medium | [답안](../../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_helium_no_tool_p236.md) | [답안](../../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_helium_numerical_p236.md) |
| Terra | medium | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_no_tool_p236.md) | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_numerical_p236.md) |
| Terra | ultra | [미채점 답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_ultra_no_tool_p236.md) | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_ultra_numerical_p236.md) |
| Luna | medium | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_no_tool_p236.md) | [답안](../../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_numerical_p236.md) |
| Luna | max | — | [중단 파일](../../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_max_numerical_p236.md) |

#### 단일 통풀이

| 모델 | 파일 |
|---|---|
| Astra low | [codex_astra_low_single_imo6.md](../../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_single_imo6.md) |
| Astra high | [codex_astra_high_single_imo6.md](../../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_high_single_imo6.md) |

### 6.6. IMO 2026 외부 기준선

| 자료 | 파일 |
|---|---|
| deedy/imo-2026 리더보드 | `README.md` |
| 실행시간·토큰·비용·시도 횟수 | [REPORT.md](../deedy_imo2026/REPORT.md) |
| 문제 원문 | `problems/` |
| 참고 풀이 | `solutions/` |
| 문항별 채점 | [P1](../deedy_imo2026/grades/problem-01.json) · [P2](../deedy_imo2026/grades/problem-02.json) · [P3](../deedy_imo2026/grades/problem-03.json) · [P4](../deedy_imo2026/grades/problem-04.json) · [P5](../deedy_imo2026/grades/problem-05.json) · [P6](../deedy_imo2026/grades/problem-06.json) |

### 6.7. Putnam 2026 원문 및 채점

| 자료 | 파일 |
|---|---|
| 문제 원문 | `2026.tex` |
| 공식 해설 | `2026s.tex` |
| Astra medium·B2 high 및 Neon 초기 채점 | [grade_putnam2026_astra_vs_neon.md](../../gpt__codex-math26__2026-12/04_putnam_2026/grade_putnam2026_astra_vs_neon.md) |
| Neon High 전 문항 채점 | [grade_putnam2026_neon_high.md](../../gemini__antigravity-math26__2026-12/04_putnam_2026/grade_putnam2026_neon_high.md) |
| Astra low · Neon Low 채점 | [grade_putnam2026_astra_vs_neon_low.md](../../gpt__codex-math26__2026-12/04_putnam_2026/grade_putnam2026_astra_vs_neon_low.md) |

### 6.8. Putnam 2026 실행 답안

| 모델 | A3·B3·D3 | A1·A2·B1·B2·C1 | C2·C3·D1·D2 |
|---|---|---|---|
| Astra low | [답안](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_no_tool_a3b3d3.md) | [답안](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_no_tool_a1a2b1b2c1.md) | [답안](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_no_tool_c2c3d1d2.md) |
| Astra medium | [답안](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_no_tool_a3b3d3.md) | [답안](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_no_tool_a1a2b1b2c1.md) | [답안](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_no_tool_c2c3d1d2.md) |
| Neon Low | [답안](../../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_low_no_tool_a3b3d3.md) | [답안](../../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_low_no_tool_a1a2b1b2c1.md) | [답안](../../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_low_no_tool_c2c3d1d2.md) |
| Neon High | [답안](../../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_high_no_tool_a3b3d3.md) | [답안](../../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_high_no_tool_a1a2b1b2c1.md) | [답안](../../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_high_no_tool_c2c3d1d2.md) |

| 별도 실행 | 파일 |
|---|---|
| Astra high B2 재실행 | [codex_astra_high_no_tool_b2.md](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_high_no_tool_b2.md) |
| Astra low 전 12문항 단일 통풀이 | [codex_astra_low_single_putnam12.md](../../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_single_putnam12.md) |