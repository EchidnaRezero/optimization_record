---
name: when-querying-or-syncing-catalog
description: "When any agent or user needs to scaffold models/experiments/issues, validate raw records, audit repos for security/supply-chain risks, synchronize SQLite and models/index.md, query models/runs, build HTML reports, or run repo integrity checks via the optrec CLI, use this skill. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or writing narrative overview/recipe prose (use when-publishing-recipes-and-reports)."
---

# When Querying or Syncing Catalog (`optrec` CLI)

Single reference for all deterministic `optrec` CLI commands (`src/optimization_record/cli.py`).

## Scaffolding (Enforced Templates)

```cmd
uv run optrec init-model <key> --model-id <id> --arch <slm|vlm|vla|dit|custom> --tags <t1,t2>
uv run optrec add-issue <key> --category <oom|gpu-kernel|cloud|accel-regression|loading-parser|security> --title "..." --symptom "..." --cause "..." --fix "..."
uv run optrec init-exp <exp_id> --model-id <id> --gpu <gpu> --mode <inference|train> --max-rounds <N>
```

## Catalog Sync & Read-Only Queries

```cmd
uv run optrec validate experiments
uv run optrec sync
uv run optrec query --target models [--arch dit] [--status analyzed]
uv run optrec query --target runs [--model <id>] [--gpu <gpu>] [--mode inference]
```

## HTML Report Build (`{{DESIGN_TEMPLATE_DIR}}` via `local/.env`)

```cmd
uv run optrec report experiments/<exp_id>
```

## Security Audit & Pre-Commit Integrity Checks

```cmd
uv run optrec audit --hf <owner/repo> [--revision <sha>]
uv run optrec audit <local_dir>
uv run optrec check-repo --root .
uv run optrec check-paths --staged --root .
```

- `audit` exits `2` on any `high` risk (`.pkl`/`.bin`, suspicious `.py` calls, `chat_template` anomalies).
- `check-repo --staged` runs automatically via `.git/hooks/pre-commit` to block hardcoded local paths, invalid `run_record.json`, or broken `models/` metadata.
