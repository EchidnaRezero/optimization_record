---
name: when-benchmarking-and-recording
description: "When a user or orchestrator needs to build offline execution plans, run approved inference or training benchmarks on local or remote GPUs (vLLM, llama.cpp, ComfyUI, PyTorch, custom engines), and capture raw RunRecord JSON, config snapshots, breakdowns, and quality artifacts, follow this procedure. Do not use for writing final summary docs or HTML reports (use when-publishing-recipes-and-reports) or pure model/technique literature research (use when-onboarding-model-or-technique)."
---

# When Benchmarking and Recording

Scaffold experiment tracking via `optrec`, enforce pre-run security and Plan-Gate checks, execute under `HardwareProbe`, and capture validated `raw/` records.

## 1. Scaffold Experiment & Pass Gates (Offline)

```cmd
uv run optrec init-exp <exp_id> --model-id <model_id> --gpu <gpu> --mode <inference|train> --max-rounds <N>
uv run optrec audit --hf <owner/repo> [--revision <sha>]
```

- Obtain user approval on `experiments/<exp_id>/design.md` (or explicit user approval for a single verified run) before provisioning any GPU runtime.
- Run local CPU offline plan/unit tests (`uv run pytest`) before remote execution.

## 2. Execute & Capture `experiments/<exp_id>/raw/<run_id>/`

1. Save config snapshot (`plan.json` or `workflow.json`) and pinned provenance (engine version, repo URL, commit SHA).
2. Run under external `HardwareProbe` (`src/optimization_record/probes.py`) and collect backend-native metrics (`http_server`, `comfyui`, `cli_runner`, or `inprocess_python`).
3. Save `run_record.json` (`status`: `ok`/`oom`/`error`, `record_level`: `verified_run`/`analyzed`) plus any requested `breakdown.json` and relative `artifacts/` matched by `label`. Never drop failed runs or fabricate metrics.
   - Follow the 3-pillar structure in `docs/metrics_guideline.md`:
     1. **Quantitative Metrics**: set `execution_scope` (`standalone` or `pipeline`), record `stages` when decomposing pipelines or engine overhead (`platform_overhead_ms` derived), use standard keys, and document custom keys in `design.md`.
     2. **Qualitative Artifacts**: save unquantifiable quality outputs as raw `artifacts/` samples (`image`, `audio`, `heatmap`, `text`, `video`, `plot`, `data`) matched by `label` instead of forcing numeric grades.
     3. **Task Reference / Sanity Band**: record task name/outcome context in `metrics` when relevant so `senior-reviewer` can check outputs against `design.md` normal ranges (latency, output/token volume, quality floor).
4. Update `experiments/<exp_id>/loop_state.json`. After 1 transient retry, escalate 2–3 repeated failures to `senior-reviewer`.

## 3. Validate Output

```cmd
uv run optrec validate experiments/<exp_id>
```
