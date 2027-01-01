# Agent Instructions — optimization_record

## Environments (Non-Service Git Project)

- **Development & Offline Testing**: Local Windows PC (CPU) with `uv`.
- **Runtime & GPU Measurement**: Remote GPU environments (Colab CLI, cloud SSH GPU servers) or explicitly requested local GPU.

## Diagnostic Axes & 4-Pillar Governance

- Follow [docs/optimization-layers.md](docs/optimization-layers.md) as the single source of truth for `D1~D6` (bottleneck diagnostic lens), `L1~L7` (inside `D3` only), and `weights` (`checkpoint`, `quant`, `format` static file boundary).
- Follow [docs/direction.md](docs/direction.md) for the 4 management pillars:
  - `bench_templates/` (`common/` + `<modality>/`, `D1~D6` templates, scripts, and eval item lists)
  - `techniques/catalog.json` (individual optimization units with multi-depth `depths: [...]`)
  - `runtimes/<runtime>/` (cross-model runtime guides: `overview.md` with `D1~D6` map, pitfalls, custom points)
  - `models/` (auto-generated hub per `(model × GPU × benchmark)`)

## Experiment vs Issue Boundary

| Category | Situation | Handling |
| --- | --- | --- |
| **Experiment (`experiments/<exp_id>/`)** | Any planned run result — speedup, slowdown, quality degradation, or OOM | Record under `raw/` -> `optrec build` automatically updates `report.md` and `models/` (champion promotion, envelope, by-quant, avoid) |
| **Issue (`issues/<exp_id>/`)** | Unexpected execution blocker preventing the planned run — code bug, kernel build failure, dependency/env conflict, loader bug | Delegate to `issue-worker` to debug, fix or document a workaround, write `issues/<exp_id>/issue.json`, then resume the experiment (promote cross-model runtime root causes to `runtimes/<runtime>/overview.md`) |

## Operating Rules

1. **Start Clean**: Run `uv run optrec start <exp_id> --model <key> --gpu <gpu> --bench <id> --kind <baseline|challenger>` (with optional `--family`) to create `experiments/<exp_id>/` and `issues/<exp_id>/` together.
2. **Keep `experiments/<exp_id>/` Pure**: Only files matching `spec.json`'s `expected_files` belong in `experiments/<exp_id>/`. Do not put debugging scripts or scratch logs inside `experiments/<exp_id>/`.
3. **Structured Data Only (Data & Hub Areas)**:
   - Schema definitions live in `src/optimization_record/schema.py`.
   - Record data strictly in JSON files: `techniques/catalog.json`, `bench_templates/**/benchmark.json`, `experiments/*/spec.json`, `experiments/*/raw/*/run.json`, `issues/*/issue.json`.
   - Never manually edit auto-generated Markdown outputs (`experiments/*/report.md`, `issues/*/issue.md`, `models/*/summary.md`, `models/index.md`, `models/*/state.json`, `models/catalog.json`, `techniques/index.md`, `runtimes/index.md`, `bench_templates/index.md`). Always regenerate them via `uv run optrec build`.
4. **Mandatory Delegation to `issue-worker`**:
   - Delegate immediately to `.agents/agents/issue-worker.md` whenever `uv run optrec check` reports `[UNPLANNED_FILES]` or an unexpected execution accident blocks a planned run twice.
   - Move any unplanned files into `issues/<exp_id>/debug/` and let `issue-worker` debug, fix or document a workaround, write `issues/<exp_id>/issue.json`, and return a one-line status so the main flow can resume.
5. **Pre-Commit Gate**: Run `uv run optrec check` and `uv run optrec build` (plus `uv run pytest` when `src/` or `tests/` changed) before committing.
