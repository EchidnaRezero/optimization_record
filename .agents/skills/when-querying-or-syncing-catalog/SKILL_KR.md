---
name: when-querying-or-syncing-catalog
description: "When any agent or user needs to validate raw run_record.json files, synchronize models/*/meta.json and experiments/**/run_record.json into the rebuildable SQLite catalog (local/runs.sqlite), regenerate models/index.md, or run read-only SQLite queries by model, architecture family, GPU, engine, mode, or verification status via the optrec CLI, use this skill. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or authoring overview/recipe/issue prose (use when-publishing-recipes-and-reports)."
---

# 카탈로그 조회 및 동기화 시 (When Querying or Syncing Catalog)

raw 레코드 검증, SQLite 모델+실행 카탈로그 재구축, `models/index.md` 재생성, 읽기 전용 조회의 단일 진실 공급원으로 로컬 `optrec` CLI(`src/optimization_record/cli.py`)를 사용한다.

## 1. Raw 레코드 검증

```cmd
uv run optrec validate experiments
```

동기화나 발행 전에 실행하여 모든 `run_record.json`이 스키마 불변 조건을 만족하는지 보장한다.

## 2. SQLite 카탈로그 동기화 및 `models/index.md` 재생성

```cmd
uv run optrec sync --runs-root experiments --models-root models --db local/runs.sqlite --index-out models/index.md
```

- `local/runs.sqlite`(`.gitignore` 처리됨, 항상 재구축 가능)의 `runs` 및 `models` 테이블을 모두 재구축한다.
- `primary_family`별로 그룹화되고 조인된 GPU 및 실행 횟수가 포함된 `models/index.md`를 자동으로 재생성한다.
- 선택 사항: `--catalog-out <path>`를 추가하면 정제된 카탈로그 JSON(로컬 경로 및 raw 옵션 제거됨)을 내보낸다.

## 3. 읽기 전용 조회 (`researcher`, `senior-reviewer`, `orchestrator`)

인덱싱된 모델 조회:
```cmd
uv run optrec query --target models --db local/runs.sqlite
uv run optrec query --target models --arch dit --status analyzed --db local/runs.sqlite
```

인덱싱된 실행 조회:
```cmd
uv run optrec query --target runs --gpu "NVIDIA L4 24GB" --db local/runs.sqlite
uv run optrec query --target runs --arch slm --mode inference --record-level analyzed --db local/runs.sqlite
```

## 4. 실험 HTML 리포트 빌드

```cmd
uv run optrec report experiments/<exp_id>
```

`report_config.json`을 생성하고 `design_template`의 `export-html.mjs`를 호출해 독립 실행형 `experiments/<exp_id>/report.html`을 생성한다.

## 5. 실행 전 정적 보안 감사 (`src/optimization_record/audit.py`)

```cmd
uv run optrec audit --hf <owner/repo> [--revision <sha>]
uv run optrec audit <local_dir>
```

수 GB급 가중치를 다운로드하지 않고 위험한 가중치 형식(`.pkl`/`.bin`), 의심스러운 `.py` 호출(`subprocess`, `os.system`, 네트워크 클라이언트, `eval`/`exec`), `chat_template` 이상 징후를 점검한다. 통과 시 종료 코드 `0`, `high` 발견 사항이 감지되면 `2`로 종료한다.

## 6. 커밋 전 이식 가능한 경로 검사 (`src/optimization_record/path_check.py`)

```cmd
uv run optrec check-paths --root .
uv run optrec check-paths --staged --root .
```

하드코딩된 로컬/머신 경로(Windows 드라이브 경로, Unix 사용자 홈 경로 또는 로컬 `file://` URI)가 포함된 커밋을 차단한다. `.git/hooks/pre-commit`을 통해 자동으로 강제된다. 머신 로컬 경로는 `local/.env`(`.gitignore` 처리됨)에 두고 추적되는 문서에는 `{{PLACEHOLDER}}`를 사용한다.
