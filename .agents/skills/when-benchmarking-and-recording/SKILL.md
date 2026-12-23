---
name: when-benchmarking-and-recording
description: "When a user or orchestrator needs to build offline execution plans, run approved inference or training benchmarks on local or remote GPUs (vLLM, llama.cpp, ComfyUI, PyTorch, custom engines), and capture raw RunRecord JSON, config snapshots, breakdowns, and quality artifacts, follow this procedure. Do not use for writing final summary docs or HTML reports (use when-publishing-recipes-and-reports) or pure model/technique literature research (use when-onboarding-model-or-technique)."
---

# When Benchmarking and Recording

Execute approved optimization combinations reproducibly across any engine or platform and capture complete, verifiable raw evidence under `experiments/<exp_id>/raw/<run_id>/`.

## 1. Verify Prerequisites and Plan Gate

1. Confirm `experiments/<exp_id>/design.md` exists and is approved by the user (or explicit user approval exists for a single `verified_run`).
2. Check target environment constraints:
   - **Local CPU (`code-builder`)**: build and validate offline plans, schemas, and recipe templates; run `pytest` without requiring a GPU.
   - **Remote/Local GPU (`gpu-runner`)**: verify available GPU model, VRAM, disk space, and session connectivity before downloading weights or starting servers.
   - Never download files >= 2 GB or install packages >= 1 GB on a local PC without explicit user approval.

## 2. Assemble Execution Plan and Provenance

Before running the workload, freeze and save the exact configuration snapshot inside `experiments/<exp_id>/raw/<run_id>/`:
- **Backend type**: `http_server` (vLLM, SGLang, llama-server), `comfyui`, `cli_runner` (llama-bench, Strata, custom binaries, `torchrun` training), or `inprocess_python`.
- **Config snapshot**: exact `argv` + `env` (`plan.json`), or exact ComfyUI workflow JSON (`workflow.json`).
- **Provenance**: engine version, git repo URL + commit SHA + dirty status for custom engines/kernels/ComfyUI custom nodes, plus CUDA/Torch/Triton versions.
- **Optimization combo**: list all applied techniques (`category`, `name`, `implementation`, `params`) so multi-technique stacks are recorded as a unit.

## 3. Execute Under External Hardware Probe

1. Wrap the workload with the external `HardwareProbe` (NVML / `nvidia-smi` polling + `psutil`) so Peak VRAM, VRAM timeline, GPU utilization, Host RAM, cold start time, and wall time are measured identically regardless of backend.
2. Collect backend-native metrics into `metrics`:
   - `http_server` (SLM/VLM): TTFT, TPOT, tok/s, input/output/reasoning tokens, `finish_reason`, server `/metrics`.
   - `comfyui` (DiT): node-by-node timings, per-step duration, total steps, resolution/frames.
   - `cli_runner` / `inprocess_python` (VLA / Train / Custom): Hz, action chunk latency, step time, samples/sec, MFU, loss/OOM flags.
3. When requested by `design.md`, capture:
   - `breakdown.json`: per-node, per-step, or prefill/decode timing and memory deltas.
   - `artifacts/`: output samples with matching `label` keys across runs (e.g., `prompt_01.webp` with `kind: "image"`, `layer_sim.png` with `kind: "heatmap"`, `out_01.txt` with `kind: "text"`).

## 4. Save Validated `run_record.json` and Checkpoint

1. Write `experiments/<exp_id>/raw/<run_id>/run_record.json` with:
   - `status`: `ok`, `oom`, or `error`
   - `record_level`: `verified_run` (single run) or `analyzed` (part of a baseline/comparison experiment)
   - `baseline_run_id`: optional reference if comparing against a baseline run
   - `artifacts`: relative paths, `kind`, `label`, and `group`
2. If the run failed (OOM, crash, timeout), still write `run_record.json` with `status: "oom"` or `"error"` and save `stderr.log` — never drop failed runs or fabricate metrics.
3. Update `experiments/<exp_id>/loop_state.json` (round index, run path, status, best run so far).
4. Enforce the 2–3 failure escalation rule: after 1 transient retry, escalate repeated failures of the same class to the orchestrator for `senior-reviewer` diagnosis.

## Completion Criteria

- `experiments/<exp_id>/raw/<run_id>/run_record.json` passes schema validation.
- Exact config snapshot and provenance are saved alongside `run_record.json`.
- Requested artifacts use relative paths and consistent `label` values across runs.
- `loop_state.json` reflects the completed or failed round accurately.
