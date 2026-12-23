---
name: when-publishing-recipes-and-reports
description: "When verified raw experiment runs and senior-reviewer verdicts are ready to be turned into HTML reports (report.html), SQLite catalog entries, runnable model recipes (models/<model>/recipes/), concise GPU summary tables (overview.md), issue logs (issues.md), or technique cards (techniques/<tech>.md), follow this procedure. Do not use for running GPU workloads (use when-benchmarking-and-recording) or unverified web research (use when-onboarding-model-or-technique)."
---

# When Publishing Recipes and Reports

Publish verified raw measurements and `senior-reviewer` outputs using deterministic `optrec` CLI commands — never hand-author HTML or fabricate numbers.

## 1. Preconditions

- Every target run has a validated `experiments/<exp_id>/raw/<run_id>/run_record.json`.
- A `senior-reviewer` verdict (`confirmed`) exists before promoting any combo to `models/<model>/recipes/` and `overview.md` as verified. Never promote `unverified_ref`, `oom`, or `error` runs.

## 2. Persist Review, Build HTML & Sync Catalog

1. Save `senior-reviewer` output to `experiments/<exp_id>/review.md` (or `reviews/<YYYY-MM-DD>_<topic>.md`).
2. Run the deterministic build/sync pipeline (`{{DESIGN_TEMPLATE_DIR}}` resolved from `--design-template-dir`, env var, or `local/.env`):
   ```cmd
   uv run optrec validate experiments/<exp_id>
   uv run optrec report experiments/<exp_id>
   uv run optrec sync
   ```

## 3. Update Top-Level Assets (`models/` & `techniques/`)

- **Recipe (`models/<key>/recipes/`)**: Export pinned launch script / JSON / workflow (no personal secrets or private prompts).
- **Overview (`models/<key>/overview.md`)**: Keep concise (GPU table, recipe/report links, 1–3 line caveats). Update `models/<key>/meta.json` summary/status if changed, then re-run `uv run optrec sync` to refresh `models/index.md`.
- **Issues (`models/<key>/issues.md`)**: Always use the CLI so category and format are enforced:
  ```cmd
  uv run optrec add-issue <key> --category <oom|gpu-kernel|cloud|accel-regression|loading-parser|security> --title "..." --symptom "..." --cause "..." --fix "..." [--env "..."] [--evidence "..."]
  ```
  *Exclude* task-specific benchmark failures or model intelligence limits (e.g., failing a math problem).
- **Techniques (`techniques/<tech_id>.md`)**: Update only when `analyzed` runs establish mechanism insights or conflicts, linking `report.html`.

## 4. Final Integrity Gate

```cmd
uv run optrec check-repo --root .
```
