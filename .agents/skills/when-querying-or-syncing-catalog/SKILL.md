---
name: when-querying-or-syncing-catalog
description: "When any agent or user needs to validate raw run_record.json files, synchronize models/*/meta.json and experiments/**/run_record.json into the rebuildable SQLite catalog (local/runs.sqlite), regenerate models/index.md, or run read-only SQLite queries by model, architecture family, GPU, engine, mode, or verification status via the optrec CLI, use this skill. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or authoring overview/recipe/issue prose (use when-publishing-recipes-and-reports)."
---

# When Querying or Syncing Catalog

Use the local `optrec` CLI (`src/optimization_record/cli.py`) as the single source of truth for validating raw records, rebuilding the SQLite model+run catalog, regenerating `models/index.md`, and running read-only queries.

## 1. Validate Raw Records

```cmd
uv run optrec validate experiments
```

Run this before syncing or publishing to guarantee every `run_record.json` satisfies schema invariants.

## 2. Sync SQLite Catalog & Regenerate `models/index.md`

```cmd
uv run optrec sync --runs-root experiments --models-root models --db local/runs.sqlite --index-out models/index.md
```

- Rebuilds both `runs` and `models` tables in `local/runs.sqlite` (`.gitignore`d, always rebuildable).
- Automatically regenerates `models/index.md` grouped by `primary_family` with joined GPU and run counts.
- Optional: add `--catalog-out <path>` to export a sanitized catalog JSON (local paths and raw options stripped).

## 3. Read-Only Queries (`researcher`, `senior-reviewer`, `orchestrator`)

Query indexed models:
```cmd
uv run optrec query --target models --db local/runs.sqlite
uv run optrec query --target models --arch dit --status analyzed --db local/runs.sqlite
```

Query indexed runs:
```cmd
uv run optrec query --target runs --gpu "NVIDIA L4 24GB" --db local/runs.sqlite
uv run optrec query --target runs --arch slm --mode inference --record-level analyzed --db local/runs.sqlite
```

## 4. Build Experiment HTML Report

```cmd
uv run optrec report experiments/<exp_id>
```

Generates `report_config.json` and invokes `design_template`'s `export-html.mjs` to produce standalone `experiments/<exp_id>/report.html`.

## 5. Pre-Execution Static Security Audit (`src/optimization_record/audit.py`)

```cmd
uv run optrec audit --hf <owner/repo> [--revision <sha>]
uv run optrec audit <local_dir>
```

Checks for risky weight formats (`.pkl`/`.bin`), suspicious `.py` calls (`subprocess`, `os.system`, network clients, `eval`/`exec`), and `chat_template` anomalies without downloading multi-GB weights. Exits `0` on pass and `2` if any `high` finding is detected.

## 6. Pre-Commit Portable Path Check (`src/optimization_record/path_check.py`)

```cmd
uv run optrec check-paths --root .
uv run optrec check-paths --staged --root .
```

Blocks commits containing hardcoded local/machine paths (Windows drive paths, Unix user-home paths, or local `file://` URIs). Enforced automatically via `.git/hooks/pre-commit`. Place machine-local paths in `local/.env` (`.gitignore`d) and use `{{PLACEHOLDER}}` in tracked docs.
