---
name: when-running-optimization-record
description: "When a user wants to onboard a new model or acceleration technique, design and run single or automated-loop GPU optimization benchmarks, debug failed or degraded optimization runs, build measurement or report code, or publish/update recipes and HTML reports in optimization_record, orchestrate the specialized agent team. Do not use for harness structural changes (use when-building-or-updating-project-harness), harness retrospectives (use when-evolving-project-harness), or generic requests lacking a model, technique, experiment, or deliverable target."
---

# When Running Optimization Record

Coordinate the 5-role team (`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`) across local CPU development and remote/local GPU benchmarking, acting as the event-loop controller for automated optimization cycles.

## Phase 0. Classify Request and Check Reuse

1. **Identify the track**:
   - **Track A — Model / Technique Onboarding**: Investigate a new model (`model_info.md`) or acceleration technique (`techniques/<tech>.md`) without running GPU workloads yet.
   - **Track B — Single Verified Run**: Execute one specific option combo on a target GPU, capture `raw/`, verify, and publish a runnable recipe + `report.html`.
   - **Track C — Automated Optimization Loop**: Draft `experiments/<exp_id>/design.md` with explicit stop rules, obtain **one** user approval before GPU use, then run the automated `[design -> execute -> review -> iterate]` loop until a stop rule triggers.
   - **Track D — Troubleshooting / Code Maintenance**: Fix core measurement/store/report code (`code-builder`) or diagnose an existing failed experiment (`senior-reviewer` -> `gpu-runner`/`code-builder` -> `scribe`).
2. **Check prior runs and checkpoints (follow-ups & partial reruns)**:
   - Never overwrite prior `experiments/<exp_id>/raw/<run_id>/` directories. Create a new `<run_id>` or `<exp_id>` for fresh attempts.
   - When resuming an interrupted loop, read `experiments/<exp_id>/loop_state.json`, verify existing `raw/*/run_record.json` files and `design.md` stop rules, and continue from the next unexecuted round instead of restarting from round 1.
   - Distinguish executed runs (`verified_run`, `analyzed`) from unexecuted or failed runs (`unverified_ref`, `oom`, `error`).

## Dual-Model Invocation Rule for `senior-reviewer`

Whenever `senior-reviewer` is required (pre-run design, escalation debugging, post-run verdict, or peer cross-check):
1. **Primary (default)**: Run non-interactive Codex CLI in strictly read-only mode:
   ```cmd
   codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s read-only -C "C:\Projects\optimization_record" "<prompt referencing exact file paths>"
   ```
   Verify `git status` before and after if needed; `senior-reviewer` must never edit files.
2. **Fallback**: If Codex CLI fails due to quota, auth, or unavailability, fall back to the Antigravity `senior-reviewer` subagent (`Model: "Gemini Carbon (High)"`) and note the fallback reason in `review.md`. Do not silently relax Codex approval/sandbox flags.
3. **Peer Review / Cross-Check**: For high-stakes architecture choices, ambiguous root causes, or contested quality verdicts, invoke **both** Primary (Codex `gpt-6.3-astra` high) and Antigravity `senior-reviewer` (`Gemini Carbon (High)`), then synthesize both verdicts in `review.md`.

## Execution Flows by Track

### Track A — Model / Technique Onboarding
1. Delegate to `researcher` (`Gemini Neon (Medium)`, subagent) with `.agents/skills/when-onboarding-model-or-technique/SKILL.md`.
2. Optionally invoke `senior-reviewer` if architecture/offload constraints are subtle.
3. Delegate to `scribe` (`Gemini Helium (Medium)`, subagent) to write `models/<model>/model_info.md` or `techniques/<tech>.md` (marking untested combos as `unverified_ref`).

### Track B — Single Verified Run (1-Round Loop)
1. Confirm target GPU, model, and option combo with the user (5-line mini-design in `experiments/<exp_id>/design.md` if GPU/download approval is needed).
2. If new code or recipe files are needed, delegate to `code-builder` (`Gemini Neon (High)`, local CPU) and require offline tests to pass first.
3. Delegate to `gpu-runner` (`Gemini Neon (Medium)`) with `.agents/skills/when-benchmarking-and-recording/SKILL.md` to execute once and save `experiments/<exp_id>/raw/<run_id>/`.
4. Run offline schema/evidence validation, then invoke `senior-reviewer` to verify `raw/` consistency and recipe readiness.
5. Delegate to `scribe` (`Gemini Helium (Medium)`) with `.agents/skills/when-publishing-recipes-and-reports/SKILL.md` to persist `review.md`, build `report.html`, sync SQLite, and update `models/<model>/overview.md` and `recipes/`.

### Track C — Automated Optimization Loop (Plan Gate -> Auto-Loop)
1. **Stage 1: Offline Design (`design.md`, zero GPU cost)**:
   - Run `researcher` (if model/techniques are new) and `senior-reviewer` to produce `experiments/<exp_id>/design.md` containing:
     - Target model, GPU, mode (`inference` or `train`), and ordered candidate combinations.
     - Explicit **Stop Rules**: success criteria (Peak VRAM, throughput/latency, quality bar), max rounds / max GPU time budget, and plateau rule (e.g., stop after 2 consecutive rounds with < 5% improvement).
     - Required `artifacts/` (DiT images, SLM heatmaps/text outputs, breakdown profiles) and expected download sizes.
2. **Plan Gate (Mandatory Single User Approval)**:
   - Present `experiments/<exp_id>/design.md` to the user and **wait for explicit approval** before invoking `gpu-runner` or provisioning any GPU.
3. **Stage 2: Autonomous Event Loop (No mid-loop interruptions within approved budget)**:
   - Initialize `experiments/<exp_id>/loop_state.json` (approved stop rules, round counter, best run ID, failure counts).
   - Repeat until a stop rule triggers:
     1. **Prepare**: If the next candidate needs code/recipe updates, call `code-builder` (local CPU) and pass offline tests.
     2. **Execute**: Call `gpu-runner` to run the candidate on target GPU and save `experiments/<exp_id>/raw/r<N>_<tag>/` + update `loop_state.json`.
     3. **Review & Decide**: Invoke `senior-reviewer` (Primary Codex `gpt-6.3-astra` high; Carbon High fallback/cross-check) to evaluate `raw/` and artifacts, returning a loop verdict:
        - `stop_goal_met` -> exit loop
        - `stop_plateau` -> exit loop (no meaningful gain over K rounds)
        - `stop_blocked` -> exit loop (external blocker requiring user action)
        - `continue_loop` -> specify exact next candidate/fix if round budget remains; otherwise exit loop (`stop_budget_reached`).
4. **Stage 3: Publish**:
   - Delegate to `scribe` (`Gemini Helium (Medium)`) to write `experiments/<exp_id>/review.md`, generate `report.html`, sync SQLite, update `models/<model>/overview.md`, `recipes/`, `issues.md` (for failed/OOM rounds), and `techniques/<tech>.md` (if mechanism findings emerged).
   - Report final summary, stop reason, best recipe path, and `report.html` link to the user.

### Track D — Troubleshooting / Code Maintenance / Doc-Code Alignment
- **Code/store/report changes**: Delegate to `code-builder` (`Gemini Neon (High)` or `Medium` for minor edits), run offline tests, and invoke `senior-reviewer` for non-trivial changes or **Doc ↔ Design/Code Alignment Review** (verifying `docs/`, `models/`, `README.md`, and `src/` stay consistent).
- **Debugging failed runs**: Invoke `senior-reviewer` on existing `raw/` logs and code -> apply fix via `code-builder` or `gpu-runner` -> record root cause in `models/<model>/issues.md` via `scribe`.

## Error Handling and Escalation Policy

- **Transient runtime error**: `gpu-runner` may retry once if confirmed transient (e.g., network hiccup, cache dir missing).
- **2–3 Failure Escalation**: If `code-builder` or `gpu-runner` hits the same class of failure (OOM, kernel crash, quality collapse, test failure) 2–3 times, stop retrying and immediately escalate full logs and config snapshots to `senior-reviewer`.
- **Hard External Blockers**: If GPU allocation fails, auth/quota expires, or a required permission is denied, halt the loop immediately, save `loop_state.json`, and report the exact cause to the user without bypassing controls.
- **Data Integrity**: Preserve failed runs (`status: "oom"` or `"error"`) in `raw/` and record them before filtering. Never substitute `null` with `0`.

## Data Transfer Rules

- Keep agent handoffs file-backed under `experiments/<exp_id>/` (`design.md`, `loop_state.json`, `raw/<run_id>/`, `review.md`, `notes.md`, `report.html`) and `reviews/<YYYY-MM-DD>_<topic>.md`.
- Keep `.agents/agents/` and `.agents/skills/` English originals cleanly separated from Korean companion docs (`docs/harness_kr/`).

## Test Scenarios

- **Normal flow (Track C)**: User asks to find the fastest L4 24GB setup for a DiT model with ComfyUI. `researcher` + `senior-reviewer` draft `experiments/<id>/design.md` with stop rules (max 3 rounds, VRAM <= 22 GB, image quality comparison). User approves once. `gpu-runner` executes rounds 1–2, `senior-reviewer` (Codex `gpt-6.3-astra` high) issues `stop_goal_met` on round 2, and `scribe` publishes `report.html`, `review.md`, `models/<model>/overview.md`, and `recipes/`.
- **Error flow (Escalation & Fallback)**: During round 2, `gpu-runner` hits repeated CUDA OOM twice. Orchestrator halts retries and escalates logs to `senior-reviewer`. Codex CLI hits a quota error; orchestrator falls back to Antigravity `senior-reviewer` (`Gemini Carbon (High)`), logs the fallback in `review.md`, and either applies the diagnosed offload fix within remaining budget or stops with `stop_blocked` while preserving `loop_state.json` and `raw/` logs.
