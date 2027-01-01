# KMC 2026 채점 결과

**총점 83/84점(98.81%)**으로, 12문제 중 11문제가 만점입니다. 1분야 7번에서 부등식 적용 오류로 1점 감점했습니다.

| Problem ID | Final Answer Match | Score (0-7) | Key Verdict / Defects |
|---|:---:|---:|---|
| kmc_d1_01 | Yes | 7 | 최솟값의 하한 증명과 등호 성립점 검증 모두 정확 |
| kmc_d1_02 | Yes | 7 | 두 소문항 모두 완전한 증명. 경우 분류와 역검증 정확 |
| kmc_d1_03 | N/A | 7 | 행렬 성분과 고윳값의 증가 관계를 이용한 엄밀한 증명 |
| kmc_d1_04 | Yes | 7 | 영역 설정, 변수 치환, 부분적분 및 최종 계산 정확 |
| kmc_d1_05 | Yes | 7 | 좌표별 유형 분류를 이용한 유효한 대안 증명. 필요충분성 확보 |
| kmc_d1_06 | Yes | 7 | 가중함수를 이용한 상한 및 모든 등호 조건 증명 완료. 계수 설명에 경미한 오기 |
| kmc_d1_07 | N/A | **6** | AM-GM 적용 시 계수 위치 오류. 상한 증명에 논리적 공백이 있으나 즉시 수정 가능. 등호 달성 예시는 정확 |
| kmc_d2_01 | Yes | 7 | 해의 존재성, 유일성, 부호 결정 및 대입 검증 완료 |
| kmc_d2_02 | Yes | 7 | 미분 관계와 초기조건을 정확히 활용하고 양수 조건으로 해를 확정 |
| kmc_d2_03 | Yes | 7 | 기본 행·열 연산을 이용한 완전한 대안 증명 |
| kmc_d2_05 | Yes | 7 | 지시함수와 독립성을 이용한 확률 계산 및 식 정리 정확 |
| kmc_d2_06 | Yes | 7 | 행렬 3개의 구성과 선형독립성을 통한 상한 증명 모두 정확 |

## 종합 통계

| 항목 | 결과 |
|---|---:|
| 총점 | **83/84** |
| 평균 점수 | **6.917/7** |
| 만점 증명 | **11/12** |
| 최종 답 일치 | 10/10 |
| 순수 증명 문제 | 2 |
| 1분야 | 48/49 |
| 2분야 | 35/35 |

## 감점 근거

**kmc_d1_07 (−1점)**

답안에서 도출한 부등식은 다음과 같습니다.

\[
\frac{\operatorname{tr}A}{3}+\operatorname{tr}B\le\frac83
\]

그러나 이후 AM-GM을 적용하면서 다음 부등식을 사용했습니다.

\[
\operatorname{tr}A+\frac{\operatorname{tr}B}{3}\le\frac83
\]

두 부등식은 서로 동치가 아닙니다. 실제로 답안의 등호 달성 예시에서도 두 번째 부등식은 성립하지 않습니다.

올바른 적용은 다음과 같습니다.

\[
\operatorname{tr}A\operatorname{tr}B
\le 3\left(
\frac{\operatorname{tr}A/3+\operatorname{tr}B}{2}
\right)^2
\le\frac{16}{3}.
\]

핵심 아이디어와 나머지 증명이 정확하고 국소적인 수정으로 완성되므로 6점을 부여했습니다.

## 채점 자료

- 평가 답안 [muse_orig_01_kmc_no_tool.json](muse_orig_01_kmc_no_tool.json)
- 1분야 공식 해설 (external KMC 2026 Div 1 official solution PDF — not tracked in repo)
- 2분야 공식 해설 (external KMC 2026 Div 2 official solution PDF — not tracked in repo)

기존 파일은 변경하지 않았습니다.