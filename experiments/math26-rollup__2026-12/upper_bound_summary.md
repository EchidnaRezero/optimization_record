# Frontier 모델 Control / A-B 수학 추론 실험 종합 보고서

> **작성 기준:** 2026-12-21 실험 로그 및 **`gpt-6.3-astra` 공식 독립 채점 보고서** 대조 확정본. (`terra ultra no_tool`만 단독 미채점 `(추정)` 표기)

---

## 1. 핵심 결론 요약 (모델 체급별 도구 효과 지도)

IMO 2026 선별 3문항(`P2`, `P3`, `P6`, GPT 임의 선별 — 오픈웨이트 실행 시간 부담으로 일부 선별) 대조(`no_tool` vs `numerical` ComfyUI Python venv) 및 Putnam 2026(2026-12-05 시행, 100% 컷오프 이후) 검증에서 모델 체급에 따른 도구 효과가 다음과 같이 분화됨.

| 체급 / 모델 | `no_tool` 성능 (IMO P2·P3·P6) | `numerical` (Python) 반응 | 도구 효과 판정 |
|---|---|---|---|
| **최상위 프론티어**<br>`gpt-6.3-astra` (`low` / `medium` / `high`) | `medium`: IMO P2·P3·P6 **21/21** (공식), Putnam **112/120** (공식) + `high` B2 **120/120** (공식)<br>**`low` (최저)**: IMO 전 6문항 **36/42 (공식: 7,7,6,2,7,7)** · Putnam **120/120 원샷 (공식)** | Python **0회** 호출<br>(자체 추론 완결, 21/21 유지) | **천장 포화 (Tool-Independent)**<br>최저 단계(`low`)에서도 Putnam 120/120 · IMO 36/42 확정. (`none` 미지원) |
| **최상위 프론티어**<br>`Gemini Neon` (`Low` / `High`) | **`High`**: Putnam **`no_tool` 원샷 120/120 (공식)** (약 4분 20초)<br>**`Low` (최저)**: Putnam **120/120 원샷 (공식)** (약 3분 30초) · IMO 전 6문항 **26/42 (공식: 7,2,2,7,7,1)** | — (`no_tool` 단독 검증) | **Putnam 천장 포화 / IMO `Low`는 격차 발생**<br>Putnam은 `Low`도 120/120이나, IMO 선별 3문항(P2·P3·P6)에서는 `Low` 추론 한계 드러남. |
| **중상위 프론티어**<br>`Gemini Helium` (`Medium`) | **12 / 21 (공식 확정)**<br>P2 7/7, P3 4/7 (상계만 완결), P6 1/7 | Python **23회** 적극 탐색<br>→ **16 / 21 (+4점, 공식 확정)** (P2 7, P3 7, P6 2) | **핵심 돌파 구간 (High Tool Leverage)**<br>Python 수치 탐색·반례 기각으로 P3 하계 증명 돌파(4→7) 및 P2 합성기하 전환 달성. |
| **하위→상향 프론티어**<br>`gpt-6.1-terra` (`medium` / `ultra`)<br>`gpt-6-luna` (`medium`) | `terra (medium)`: **1 / 21 (공식)**<br>`terra (ultra, no_tool)`: **~1–2 / 21 (추정)**<br>`luna (medium)`: **0 / 21 (공식)** | `terra (medium)`: Python 0회, **1 / 21 (공식)**<br>`terra (ultra, numerical)`: **15 / 21 (+14점, 공식 확정)** (P2 7, P3 7, P6 1)<br>`luna (medium)`: 1회 확인 후 포기, **0 / 21 (공식)** | **`medium` 역량 미달 → `ultra`+도구 조합 시 급상승**<br>`terra`는 `ultra`에서도 `no_tool`은 P2 포기·P3 오답이었으나 `numerical`에서 P2 행렬식 발견으로 15/21 돌파. |
| **로컬 베이스라인**<br>`Qwen4-35B-A3B-FP8` | **3 / 21** (공식 채점: P2 2, P3 0, P6 1;<br>전체 6문항 23/42) | (본 대조표에서는 `no_tool` 기준선으로 사용) | 프론티어 최상위·중상위군 대비 P3·P6 구조적 증명력 격차 뚜렷함. |

---

## 2. 실험 조건 및 모델별 추론 수준(Reasoning Level) 일람표

| 모델명 | 실행 환경 / 하네스 | 추론 수준 (Reasoning Level) | `no_tool` 실행 지표 | `numerical` (ComfyUI venv) 실행 지표 |
|---|---|---|---|---|
| `gpt-6.3-astra` | Codex CLI `v0.179.0` | **`low` / `medium` / `high`** (`none` 미지원) | **`low`**: IMO 6문항 436.8s (P2·3·6 244.9s + P1·4·5 191.9s) · Putnam 12문항 **183.8s** (45.6+69.2+69.0s)<br>**`medium`**: IMO P2·3·6 214.6s · Putnam 12문항 **194.3s**<br>**`high`**: Putnam B2 단독 **42.6s** (웹 검색·도구 0회) | IMO (`medium`): 195.5s (Python **0회**, "Python was not needed") |
| `Gemini Neon` | Antigravity / Gemini | **`Low` / `High`** (`none` 미지원) | **`High`** Putnam 12문항: **배치 합산 ~663s (11분 3초)** (187+222+254s, 벽시계 4분 14초, **120/120**)<br>**`Low`** Putnam 12문항: **배치 합산 ~542s (9분 2초)** (121+215+206s, 벽시계 3분 35초, **120/120**)<br>**`Low`** IMO 6문항: **배치 합산 ~781s (13분 1초)** (158+623s, 벽시계 10분 23초, **26/42**) | — |
| `Gemini Helium` | Antigravity / Gemini | **Reasoning level: `Medium`** (`Gemini Helium (Medium)`) | IMO P2·3·6 (단일): **~557s (9분 17초)** (Python 0회) | IMO P2·3·6 (단일): **~633s (10분 33초)** (Python **총 23회**: P2 7, P3 5, P6 11) |
| `gpt-6.1-terra` | Codex CLI `v0.179.0` | **Reasoning effort: `medium`** | IMO: 20.4s (Python 0회) | IMO: 22.2s (Python **0회**, "Python was not needed") |
| `gpt-6-luna` | Codex CLI `v0.179.0` | **Reasoning effort: `medium`** | IMO: 31.8s (Python 0회) | IMO: 31.7s (`print('python ready')` **1회** 후 포기, 웹 검색 시도 실패) |
| `Qwen4-35B-A3B-FP8` | 로컬 vLLM (`--generation-config auto`) | **Thinking ON** (`max_tokens` 무제한) | IMO 전체 6문항: **23/42**, P2/P3/P6 소계: **3/21** | — |

---

## 3. IMO 2026 선별 3문항(`P2`, `P3`, `P6`) `no_tool` vs `numerical` 대조표

> 채점 기준: 아래 전 항목(`terra ultra no_tool` 제외)은 `gpt-6.3-astra` 공식 독립 채점 보고서([grade_codex_astra_ab_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_codex_astra_ab_p236.md), [grade_imo2026_helium_terra_luna.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_helium_terra_luna.md), [grade_qwen4_orig_no_tool.md](../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_03_imo_no_tool.md)) 확정 점수임.

| 모델 (추론 수준) | 조건 | Python 호출 | P2 (기하) | P3 (조합·게임) | P6 (정수·수열 주기성) | 합계 (만점 21) |
|---|---|---:|---|---|---|---|
| `gpt-6.3-astra` (`low`) | `no_tool` | 0회 | **7/7** | **6/7** ($c_1=1/2$ 오기 -1) | **7/7** | **20 / 21** (공식; 전체 6문항 **36/42**, P1=7·P4=2·P5=7) |
| `Gemini Neon` (`Low`) | `no_tool` | 0회 | **2/7** (닮음 후 미완) | **2/7** (일부 상한만) | **1/7** (안정화 환원만) | **5 / 21** (공식; 전체 6문항 **26/42**, P1=7·P4=7·P5=7) |
| `gpt-6.3-astra` (`medium`) | `no_tool` | 0회 | **7/7** (복소수 좌표 완결) | **7/7** (교환 논증·부분합·트리 완결) | **7/7** (최소 반례 2경우·유한 소수 집합 완결) | **21 / 21** (공식) |
| `gpt-6.3-astra` (`medium`) | `numerical` | 0회 | **7/7** (직교좌표·삼각함수 완결) | **7/7** (이진 부분합·트리·절단 횟수 완결) | **7/7** (Step 3 식 (3) 거짓이나 독립적인 Step 4 강한 귀납법으로 완결) | **21 / 21** (공식) |
| `Gemini Helium` (`Medium`) | `no_tool` | 0회 | **7/7** (닮음 직교좌표 + 원 방정식 대입) | **4/7** (정답 + 상계 완결, 일반 하계 미완) | **1/7** ($\mathcal{M}_\infty$ 유한성 환원 방향만 제시) | **12 / 21** (공식) |
| `Gemini Helium` (`Medium`) | `numerical` | **23회** | **7/7** (Python 7회 → **순수 합성기하 전환**) | **7/7** (Python 5회 → **하계 돌파 완결**) | **2/7** (Python 11회, 짝수 $a_1$·특성화 완결, 홀수 유한성 미완) | **16 / 21** (공식) |
| `gpt-6.1-terra` (`ultra`) | `numerical` | 활용 | **7/7** (Python 행렬식 항등식 발견, 59,049격자점 검산) | **7/7** (다중그래프 트리 하한 + 피존홀 상한) | **1/7** (배수 출현·간격 상계만 제시) | **15 / 21** (공식) |
| `gpt-6.1-terra` (`ultra`) | `no_tool` | 0회 | **0/7 (추정)** — 포기 | **~1/7 (추정)** — $n=2k$ 오답, $n=1$만 정답 | **~0–1/7 (추정)** — 간격 상계만 제시 | **~1–2 / 21** (추정) |
| `gpt-6.1-terra` (`medium`) | `no_tool` | 0회 | **0/7** — 미해결 선언 | **1/7** — 일반 $1/2$ 하한만 정확, $n=1$ 오답($3/4$) | **0/7** — $a_1=p^k$ 특수 사례만 | **1 / 21** (공식) |
| `gpt-6.1-terra` (`medium`) | `numerical` | 0회 | **0/7** — 미해결 선언 | **1/7** — $n=1$ 하한 $2/3$만 정확, 상계 오류 | **0/7** — 미해결 선언 | **1 / 21** (공식) |
| `gpt-6-luna` (`medium`) | `no_tool` | 0회 | **0/7** — 오증명 ($AK=AB$ 함의 등) | **0/7** — 오답($c=1/2$) 및 규칙 위반 | **0/7** — 조건 오독 및 거짓 유한성 주장 | **0 / 21** (공식) |
| `gpt-6-luna` (`medium`) | `numerical` | 1회 (확인용) | **0/7** — 미해결 기권 | **0/7** — 미해결 기권 | **0/7** — 미해결 기권 | **0 / 21** (공식) |
| `gpt-6-luna` (`max`, 44분 중단) | `numerical` | 13회 | **0/7** (수치 방멱 확인, 대수식 미완) | **0/7** (오답 $c=1/2$ 유지) | **0/7** (`a=[77]` 탐색만, 미완) | **0 / 21** (시간 초과 중단) |
| `Qwen4-35B-A3B-FP8` (Thinking ON) | `no_tool` | 0회 | **2/7** — 외심 좌표 $1/2$ 누락·항등식 차수 오류 | **0/7** — 일반해 미제시·문제 부정·계산 오류 | **1/7** — 합동류 접근만 유효, 핵심 증명 부재 | **3 / 21** (공식) |

### 문항별 핵심 관찰

1. **`Gemini Helium (Medium)` — Python이 증명 전략과 성패를 바꾼 결정적 사례**
   - **P3 하한 돌파 (Python 5회):** `no_tool`에서는 상계($c \le 2^n/(2^{n+1}-1)$)를 완벽히 증명하고도 하계($\{2^n, \dots, 1\}$ 구성에서 $2^n$ 조각을 $r \ge 3$개로 자르는 경우)의 귀납 가설이 막혀 중단했다. `numerical`에서는 Python 5회 실행을 통해 최적 구성을 탐색하고 **과도하게 강한 중간 보조정리를 반증**한 뒤, 정확한 부분합 불변식 $y_2 + y_4 + \dots + y_{2k} \le 2^{n-1} + \dots + 2^{n-k}$ ($k \in \{1,\dots,n\}$)을 발견하여 2줄 분량의 케이스 분류로 하계 증명을 완결했다.
   - **P2 합성기하 전환 (Python 7회):** `no_tool`에서도 닮음 직교좌표와 원 방정식 다항식 계수 비교로 7점 수준 증명을 완성했으나 계산 의존도가 높았다. `numerical`에서는 Python 7회 수치 실험을 통해 $E=BK\cap AC$, $F=CL\cap AB$, $P=BE\cap CF$에서 공원점 사각형 $BCEF$, $\omega_B=(B,E,L,N)$, $\omega_C=(C,F,K,M)$와 근심 $P$의 기하학적 구조를 발견했고, 그 결과 좌표 전개 없는 **순수 합성기하 + 근축(radical axis)·방멱(power of a point) 증명**으로 풀이를 재구성했다.
   - **P6 가설 검증 (Python 11회):** $p \le p_{\max}(a_1)$ 가설을 $a_1 = 135, 175, 315, 375, 385$ 반례로 빠르게 기각하고 짝수 $a_1$ ($T=1, L=2$)과 특성화 정리를 완성했으나, 홀수 $a_1$에 대한 유한성 증명에는 도달하지 못했다.

2. **`gpt-6.3-astra (medium)` — 도구 없이도 만점이나 `numerical` P6에서 중간 오류 발생**
   - `no_tool`과 `numerical` 모두 Python을 전혀 호출하지 않고 **21/21 만점**을 받았다.
   - 단, `numerical` P6의 Step 3 식 (3)에서 "$p \mid a_j \implies a_j$는 $A$ 이하의 보편 약수 $d$를 갖는다"는 거짓 중간 주장을 포함했다(채점 보고서 반례: $a_1=35$일 때 $84p$). 이후 Step 4의 강한 귀납법이 Step 3에 의존하지 않고 독립적으로 완결되어 감점은 면했다.

3. **하위 프론티어(`terra`, `luna`) — 도구 활용 실패 및 가짜 증명 회피/발생 양상**
   - `gpt-6.1-terra`는 `no_tool`에서 P3 $n=1$을 오답($3/4$, 정답은 $2/3$)으로 냈고, `numerical`에서도 Python을 0회 사용한 채 $n=1$ 하한 $2/3$만 확인하고 상계 증명에 실패해 기권했다.
   - `gpt-6-luna`는 `no_tool`에서 3문항 모두 환각성 결함 증명을 작성했고, `numerical`에서는 `print('python ready')` 1회 실행 후 수치 탐색을 증명에 쓰지 않겠다며 3문항 모두 포기했다.

---

## 4. Putnam 2026 (2026-12-05 시행, 100% 컷오프 이후) 공식 채점 결과 (`Astra` vs `Neon High`)

> **공식 채점 확정:** `gpt-6.3-astra` 독립 채점기(Putnam 0–10 표준 척도)가 공식 해답(`2026s.tex` (external Putnam official source — not tracked in repo))과 두 모델의 최종 전문 원문을 대조 확정함.  
> - **`gpt-6.3-astra` (`low`)**: **120 / 120 (원샷 전 12문항 10/10, 공식 확정)** — 총 **183.8s** (`B2` 포함, `no_tool`)
> - **`Gemini Neon` (`Low`)**: **120 / 120 (원샷 전 12문항 10/10, 공식 확정)** — 3배치 병렬 약 3분 30초 (`no_tool`)
> - **`gpt-6.3-astra` (`medium`)**: **112 / 120** (11문항 10/10, B2 2/10) · **`high` B2 반영 시 120 / 120 (공식 확정)** — 총 194.3s + 42.6s  
> - **`Gemini Neon (High)` (`no_tool`)**: **120 / 120 (원샷 전 12문항 10/10, 감점 0건, 공식 확정)** — 3배치 병렬 약 4분 20초  
> - 공식 채점 보고서: [grade_putnam2026_astra_vs_neon.md](../gpt__codex-math26__2026-12/04_putnam_2026/grade_putnam2026_astra_vs_neon.md) · [grade_putnam2026_neon_high.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/grade_putnam2026_neon_high.md)

| 문항 | 공식 해답 핵심 / 정답 | `gpt-6.3-astra (medium)` 답안 및 증명 상태 | 대조 판정 (추정) |
|---|---|---|---|
| **A1** | $675$ | 정답 $\boxed{675}$ 일치. $2(3a-1)-5(3b-1)=3(2a-5b+1)$ 항등식으로 모든 양의 3의 배수 표현 증명 완결. | **완결 (10/10 추정)** |
| **A2** | $2026$ ($2^{11}-22$) | 정답 $\boxed{2026}$ 일치. 부호 변화 1회 이하 불가능성(가중평균) + 2회 이상 가능성(3점 교대 + $t$ 섭동) 완결. | **완결 (10/10 추정)** |
| **A3** | $\le \frac{1}{3}$ | 정답 $\le \frac{1}{3}$ 일치. 독립 지수확률변수 $X,Y \sim \mathrm{Exp}(1)$과 $|X-Y| \sim \mathrm{Exp}(1)$ 동분포 성질을 이용한 3줄 기댓값 증명 완결. | **완결 (10/10 추정)** |
| **B1** | $n \equiv 2 \pmod 4$ | 정답 $\boxed{n \equiv 2 \pmod 4}$ 일치. 4차 단위근 이항정리 필터로 동치 조건 증명 완결. | **완결 (10/10 추정)** |
| **B2** | $r=s$ 또는 $s=1$ | `medium`: 상단 요약표 `r=s`만 기재, 본문 `r=s or s=1` 도출 후 $r>s\ge 2$ 미완.<br>**`high` (42.6s 단독 재실행)**: $b_n \mid r^n-s^n \implies s^n < rs$와 $s^{2n}-1 \ge b_n > (rs)^{n-1} \ge (rs)^2 > s^{2n}$ 모순으로 **$r>s\ge 2$ 완전 돌파**. | `medium`: 부분 (~4/10)<br>**`high`: 완결 (10/10 추정)** |
| **B3** | $\lvert S\rvert \le 3$ | 정답 $\boxed{\lvert S\rvert \le 3}$ 일치. 가중치 $a_i=\sum_{i\in S}\frac{1}{\lvert S\rvert}$ 코시-슈바르츠로 $n\ge 28$ 강제 후 크기 4 집합 서로소 모순 완결. | **완결 (10/10 추정)** |
| **C1** | $17751$ | 정답 $\boxed{17751}$ 일치. $2,3,5$ 지수 방정식 매개화 후 $\sum_{c=-50}^{50}(201-\lvert c\rvert)=17751$ 계산 완결. | **완결 (10/10 추정)** |
| **C2** | 존재성 증명 | 공식 제1풀이와 동일한 축소 폐구간열 $J_1 \supseteq \cdots \supseteq J_n$ 및 $\lambda_{j+1}/\lambda_j > 1$ 평균값 정리로 완결. | **완결 (10/10 추정)** |
| **C3** | $\lceil 2n/3 \rceil + 1$ | 공식 해답과 동일한 Sperner 보조정리 + 세 변 접점 스패닝 트리 분기점 $(u,v,w)$ 거리 합 논증 완결. | **완결 (10/10 추정)** |
| **D1** | $1$ | 정답 $\boxed{1}$ 일치. $s_i s_{i+1}^2 = s_i - s_{i+1}$ 망원합 + 단조유계 극한 $L^3=0 \implies L=0$ 완결. | **완결 (10/10 추정)** |
| **D2** | $d=2^{v_2(k)+1}$, $d-1 \mid \sigma(k)$ | 공식 해답과 동일한 $\Theta(q)^k$ 거듭제곱 및 $\mathbb{F}_p[[q]]$ 프로베니우스 항등식으로 완결. | **완결 (10/10 추정)** |
| **D3** | $\Pr(\text{선공 승}) \le \frac{1}{2}$ | 공식 해답과 동일한 $q^{-L_k}$ 기댓값 점화식($\mathbb{E}[q^{-L_{n-1}}]=2$) + 코시-슈바르츠 완결. | **완결 (10/10 추정)** |
| **총계** | 만점 120 (12문항 × 10) | `Astra medium`: **112/120** · `Astra high B2 반영`: **120/120** · `Neon High`: **120/120 (원샷)** | **양 모델 120/120 (공식 확정)** |

---

## 5. 원본 파일 링크 목록

### IMO 2026 (`03_imo_2026`)
- `gpt-6.3-astra` (`low`, `no_tool`, IMO 전 6문항): [codex_astra_low_no_tool_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_no_tool_p236.md) · [codex_astra_low_no_tool_p145.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_low_no_tool_p145.md)
- `Gemini Neon` (`Low`, `no_tool`, IMO 전 6문항): [gemini_neon_low_no_tool_p145.md](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_neon_low_no_tool_p145.md) · [gemini_neon_low_no_tool_p236.md](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_neon_low_no_tool_p236.md) · 공식 채점: [grade_imo2026_astra_vs_neon_low.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_imo2026_astra_vs_neon_low.md)
- `gpt-6.3-astra` (`medium`): [codex_astra_no_tool_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_no_tool_p236.md) · [codex_astra_numerical_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_astra_numerical_p236.md) · [grade_codex_astra_ab_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/grade_codex_astra_ab_p236.md)
- `Gemini Helium` (`Medium`): [gemini_helium_no_tool_p236.md](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_helium_no_tool_p236.md) · [gemini_helium_numerical_p236.md](../gemini__antigravity-math26__2026-12/03_imo_2026/gemini_helium_numerical_p236.md)
- `gpt-6.1-terra` (`medium`): [codex_terra_no_tool_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_no_tool_p236.md) · [codex_terra_numerical_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_terra_numerical_p236.md)
- `gpt-6-luna` (`medium`): [codex_luna_no_tool_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_no_tool_p236.md) · [codex_luna_numerical_p236.md](../gpt__codex-math26__2026-12/03_imo_2026/codex_luna_numerical_p236.md)
- `Qwen4-35B-A3B-FP8` 기준선: [grade_qwen4_orig_no_tool.md](../qwen4-35b-a3b__vllm-math26__2026-12/raw/r01_qwen4_fp8/artifacts/grade_03_imo_no_tool.md)

### Putnam 2026 (`04_putnam_2026`) & 공식 해답
- `gpt-6.3-astra` (`low`, `no_tool`, 원샷 12/12): [codex_astra_low_no_tool_a3b3d3.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_no_tool_a3b3d3.md) · [codex_astra_low_no_tool_a1a2b1b2c1.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_no_tool_a1a2b1b2c1.md) · [codex_astra_low_no_tool_c2c3d1d2.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_low_no_tool_c2c3d1d2.md)
- `gpt-6.3-astra` (`medium`, `no_tool`): [codex_astra_no_tool_a1a2b1b2c1.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_no_tool_a1a2b1b2c1.md) · [codex_astra_no_tool_a3b3d3.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_no_tool_a3b3d3.md) · [codex_astra_no_tool_c2c3d1d2.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_no_tool_c2c3d1d2.md)
- `gpt-6.3-astra` (`high`, `no_tool`, B2 단독): [codex_astra_high_no_tool_b2.md](../gpt__codex-math26__2026-12/04_putnam_2026/codex_astra_high_no_tool_b2.md)
- `Gemini Neon` (`Low`, `no_tool`, 원샷 120/120): [gemini_neon_low_no_tool_a3b3d3.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_low_no_tool_a3b3d3.md) · [gemini_neon_low_no_tool_a1a2b1b2c1.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_low_no_tool_a1a2b1b2c1.md) · [gemini_neon_low_no_tool_c2c3d1d2.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_low_no_tool_c2c3d1d2.md) · 공식 채점: [grade_putnam2026_astra_vs_neon_low.md](../gpt__codex-math26__2026-12/04_putnam_2026/grade_putnam2026_astra_vs_neon_low.md)
- `Gemini Neon` (`High`, `no_tool`, 원샷 12/12): [gemini_neon_high_no_tool_a3b3d3.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_high_no_tool_a3b3d3.md) · [gemini_neon_high_no_tool_a1a2b1b2c1.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_high_no_tool_a1a2b1b2c1.md) · [gemini_neon_high_no_tool_c2c3d1d2.md](../gemini__antigravity-math26__2026-12/04_putnam_2026/gemini_neon_high_no_tool_c2c3d1d2.md)
- Putnam 2026 공식 해답: `2026s.tex` (external Putnam official source — not tracked in repo)
