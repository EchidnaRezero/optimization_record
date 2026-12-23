---
name: when-publishing-recipes-and-reports
description: "When verified raw experiment runs and senior-reviewer verdicts are ready to be turned into HTML reports (report.html), SQLite catalog entries, runnable model recipes (models/<model>/recipes/), concise GPU summary tables (overview.md), issue logs (issues.md), or technique cards (techniques/<tech>.md), follow this procedure. Do not use for running GPU workloads (use when-benchmarking-and-recording) or unverified web research (use when-onboarding-model-or-technique)."
---

# When Publishing Recipes and Reports

Transform verified `experiments/<exp_id>/raw/` measurements and `senior-reviewer` outputs into compact, immediately reusable recipes and self-contained visual HTML reports without fabricating or distorting any numbers.

## 1. Verify Inputs Before Publishing

1. Confirm every target run has a valid `experiments/<exp_id>/raw/<run_id>/run_record.json`.
2. Confirm a `senior-reviewer` verdict exists (`confirmed` required before promoting a configuration to `models/<model>/recipes/` and `overview.md` as verified).
3. Never promote `unverified_ref`, `oom`, or `error` runs into verified recipe rows. Route confirmed failure root causes to `models/<model>/issues.md` instead.

## 2. Persist Review and Build Intermediate Layer (`experiments/<exp_id>/`)

1. Save the `senior-reviewer` output verbatim/structured to `experiments/<exp_id>/review.md` (or `reviews/<YYYY-MM-DD>_<topic>.md` for pre-run or cross-model reviews).
2. Run the deterministic report generator and SQLite store sync via `optrec` CLI (no manual HTML authoring required):
   ```cmd
   uv run optrec validate experiments/<exp_id>
   uv run optrec sync --runs-root experiments --db local/runs.sqlite
   uv run optrec report experiments/<exp_id>
   ```
   - `optrec report` generates `experiments/<exp_id>/report_config.json` (following `design_template` `unit-a` or `ai-showcase-detail` schema) and invokes `{{DESIGN_TEMPLATE_DIR}}/scripts/export-html.mjs` (resolved via `--design-template-dir`, `DESIGN_TEMPLATE_DIR` env var, or `local/.env`) to validate and emit a standalone `experiments/<exp_id>/report.html`.
   - Single run (`1` record): emits a single-run observation table (`관측 대상`) with metrics, raw links, and captured artifacts.
   - Multiple runs (`>= 2` records): emits a comparison table (`조작 대상`) with speedup/VRAM/status columns and `artifacts/` links matched by `label`.
   - When richer narrative context (`notes.md`, `review.md`) or visual artifact comparison blocks (`ai-showcase-detail`) are needed, enrich `report_config.json` and re-run `export-html.mjs`.
3. Verify `report.html` uses relative links to `raw/...` and contains no local absolute paths or secrets.

## 3. Publish Top-Level Reusable Assets (`models/` and `techniques/`)

1. **Runnable Recipe (`models/<model_id>/recipes/<gpu>_<profile>.*`)**:
   - Export the verified launch script, JSON/YAML config, or ComfyUI workflow JSON with pinned versions/commits so another project can adopt it directly with zero guesswork.
2. **Concise Model Overview (`models/<model_id>/overview.md`)**:
   - Keep it short and scannable:
     - GPU-by-GPU verified summary table (`GPU | Status | Engine & Combo | Peak VRAM | Speed | Quality | Recipe | Report HTML`).
     - Copy-paste / file-path quick start for the top verified recipe per GPU.
     - 1–3 line caveats (OOM triggers, required commit/version).
   - Link to `model_info.md`, `issues.md`, and `experiments/<exp_id>/report.html` rather than duplicating prose or embedding heavy images.
3. **Issues & Technique Cards (when applicable)**:
   - Append confirmed runtime/optimization failure diagnoses and workarounds to `models/<model_id>/issues.md` following these scope rules:
     - **Include**: OOM and memory limits (VRAM, Host RAM, KV cache, offload); GPU architecture / SM capability / effective VRAM limits; kernel, engine, custom-node, and CUDA/library version conflicts; cloud/platform constraints (Colab/RunPod cgroup RAM, FUSE prefetch, ephemeral cache paths); quantization/acceleration speed regressions or quality collapses; loading, parser, and serving-flag pitfalls (`max_model_len`, `finish_reason=length` truncation); **security & supply-chain blocklist incidents** (compromised/malicious HF repos, pickle `.pkl`/`.bin` risks, tampered `.py` or `chat_template`, compromised custom nodes/packages, plus safe pinned alternatives).
     - **Exclude**: task-specific benchmark problem failures, grading deductions, or intrinsic model intelligence limits (e.g., failing a specific math competition problem), as well as one-off network hiccups or typos.
   - Update `techniques/<tech_id>.md` when an `analyzed` experiment establishes new mechanism insights, sensitivity bounds, or combination conflicts, linking directly to `report.html`.
4. **Root Index (`README.md`)**:
   - Update the top-level Model × GPU status index table with links to updated `models/<model_id>/overview.md`.

## 4. Storage Hygiene

- Keep Git-tracked artifacts lightweight (JSON, Markdown, SVG, compressed representative comparison images). Ensure large raw profiler traces (`nsys`, `torch.profiler`), uncompressed image dumps, and large videos remain excluded by `.gitignore`.

## Completion Criteria

- `experiments/<exp_id>/report.html` and `review.md` exist and match `raw/*/run_record.json` numbers exactly.
- SQLite index sync succeeds with zero validation errors.
- `models/<model_id>/overview.md` and `recipes/` clearly distinguish `verified_run` / `analyzed` from `unverified_ref`.
- No secrets, credentials, or local machine paths appear in published documents or HTML.
