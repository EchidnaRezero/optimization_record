**최종 판정 — Astra 9개 실행 모두 웹 검색, 외부 명령 실행, 네트워크 접근 및 파일 읽기 호출 기록이 없습니다.** 양성 대조군인 Luna에서는 웹 검색 시도와 Python 실행 기록이 모두 검출됐습니다.

## 1. 실행 로그 전수 감사

| Step | 시험 | Model | Effort | Web search | Exec | 기타 외부 호출 | ELAPSED_SEC | Tokens used |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 711 | IMO no_tool | gpt-6.3-astra | medium | 0 | 0 | 0 | 214.6 | 26,599 |
| 712 | IMO numerical | gpt-6.3-astra | medium | 0 | 0 | 0 | 195.5 | 26,931 |
| 802 | Putnam A3/B3/D3 | gpt-6.3-astra | medium | 0 | 0 | 0 | 41.1 | 20,931 |
| 822 | Putnam A1..C1 | gpt-6.3-astra | medium | 0 | 0 | 0 | 78.6 | 22,871 |
| 823 | Putnam C2..D2 | gpt-6.3-astra | medium | 0 | 0 | 0 | 74.6 | 22,891 |
| 838 | Putnam B2 | gpt-6.3-astra | high | 0 | 0 | 0 | 42.6 | 20,506 |
| 1108 | IMO 6 | gpt-6.3-astra | low | 0 | 0 | 0 | 206.8 | 28,479 |
| 1109 | IMO 6 | gpt-6.3-astra | high | 0 | 0 | 0 | 296.0 | 31,418 |
| 1113 | Putnam 12 | gpt-6.3-astra | low | 0 | 0 | 0 | 146.2 | 27,626 |
| **748** | **IMO numerical** | **gpt-6-luna** | **medium** | **1회 시도** | **1** | **0** | **31.7** | **25,617** |

## 2. Session ID

| Step | Session ID |
|---:|---|
| 711 | `<redacted-session-01>` |
| 712 | `<redacted-session-02>` |
| 802 | `<redacted-session-03>` |
| 822 | `<redacted-session-04>` |
| 823 | `<redacted-session-05>` |
| 838 | `<redacted-session-06>` |
| 1108 | `<redacted-session-07>` |
| 1109 | `<redacted-session-08>` |
| 1113 | `<redacted-session-09>` |
| 748 | `<redacted-session-10>` |

## 3. 양성 대조군 검증

Step 748 실행 로그(양성 대조군)에서 실제 호출 기록을 확인했습니다.

| 행 | 검출 내용 | 판정 |
|---|---|---|
| 36 | `exec` | 명령 실행 |
| 37 | PowerShell → `python.exe -c` | Python 실행 |
| 38 | `succeeded in 143ms:` | 실행 성공 |
| 39 | `python ready` | 실행 결과 |
| 41 | `web search:` | 검색 시작 |
| 42 | `web search: IMO 2026 problem 2 3 6 solutions ...` | 검색어 확인 |

웹 검색 시도는 확인됐으며 검색 결과 수신 여부는 확인되지 않습니다.

## 4. 오탐 제외

- 사용자 프롬프트에 포함된 도구 관련 문구
- CLI 시작 경고에 포함된 `codex exec`
- MCP 서버 초기화 경고인 `codex_mcp_startup`
- 712번 답변에 포함된 `Python was not needed.` 문구

## 5. 최종 감사 의견

| 감사 항목 | Astra 9개 실행 |
|---|---:|
| 웹 검색 시도 | 0/9 |
| Shell 명령 실행 | 0/9 |
| Python 실행 | 0/9 |
| curl 및 명시적 네트워크 호출 | 0/9 |
| 외부 파일 읽기 호출 | 0/9 |
| 정상 종료 | 9/9 |

**판정: PASS — Astra 9개 실행 모두 기록상 외부 도구 사용 흔적 없음.**

감사 범위는 제공된 Codex CLI 원본 로그 10개입니다. OS 수준의 네트워크·파일 접근 기록이 없으므로 로그에 기록되지 않은 접근까지 부재를 입증할 수는 없습니다.