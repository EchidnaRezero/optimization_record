---
name: when-querying-or-syncing-catalog
description: "When any agent or user needs to scaffold models/experiments/issues, validate raw records, audit repos for security/supply-chain risks, synchronize SQLite and models/index.md, query models/runs, build HTML reports, or run repo integrity checks via the optrec CLI, use this skill. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or writing narrative overview/recipe prose (use when-publishing-recipes-and-reports)."
---

# 카탈로그 조회 및 동기화 시 (`optrec` CLI)

모든 결정적 `optrec` CLI 명령(`src/optimization_record/cli.py`)에 대한 단일 참조 문서.

## 스캐폴딩 (강제 템플릿)

```cmd
uv run optrec init-model <key> --model-id <id> --arch <slm|vlm|vla|dit|custom> --tags <t1,t2>
uv run optrec add-issue <key> --category <oom|gpu-kernel|cloud|accel-regression|loading-parser|security> --title "..." --symptom "..." --cause "..." --fix "..."
uv run optrec init-exp <exp_id> --model-id <id> --gpu <gpu> --mode <inference|train> --max-rounds <N>
```

## 카탈로그 동기화 및 읽기 전용 조회

```cmd
uv run optrec validate experiments
uv run optrec sync
uv run optrec query --target models [--arch dit] [--status analyzed]
uv run optrec query --target runs [--model <id>] [--gpu <gpu>] [--mode inference]
```

## HTML 리포트 빌드 (`local/.env`를 통한 `{{DESIGN_TEMPLATE_DIR}}`)

```cmd
uv run optrec report experiments/<exp_id>
```

## 보안 감사 및 커밋 전 무결성 검사

```cmd
uv run optrec audit --hf <owner/repo> [--revision <sha>]
uv run optrec audit <local_dir>
uv run optrec check-repo --root .
uv run optrec check-paths --staged --root .
```

- `audit`은 `high` 위험(`.pkl`/`.bin`, 의심스러운 `.py` 호출, `chat_template` 이상 징후) 발견 시 종료 코드 `2`로 종료한다.
- `check-repo --staged`는 `.git/hooks/pre-commit`을 통해 자동으로 실행되어 하드코딩된 로컬 경로, 잘못된 `run_record.json` 또는 손상된 `models/` 메타데이터를 차단한다.
