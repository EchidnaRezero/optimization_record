---
name: when-running-optimization-record
description: "When a user wants to onboard a new model or acceleration technique, design and run single or automated-loop GPU optimization benchmarks, debug failed or degraded optimization runs, build measurement or report code, or publish/update recipes and HTML reports in optimization_record, orchestrate the specialized agent team. Do not use for harness structural changes (use when-building-or-updating-project-harness), harness retrospectives (use when-evolving-project-harness), or generic requests lacking a model, technique, experiment, or deliverable target."
---

# When Running Optimization Record

Coordinate the 5-role team (`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`) using each role's model and execution settings defined in `.agents/agents/<role>.md`.

## Phase 0. Classify Request and Check Reuse

1. **Identify the track**:
   - **Track A — Onboarding**: Document a new model (`model_info.md`) or technique (`techniques/<tech>.md`) offline.
   - **Track B — Single Verified Run**: Run one approved option combo on a target GPU, capture `raw/`, verify, and publish recipe + `report.html`.
   - **Track C — Automated Optimization Loop**: Draft `experiments/<exp_id>/design.md` with stop rules, get **one** user approval before GPU use, then run `[prepare -> execute -> review -> iterate]` until a stop rule triggers.
   - **Track D — Code / Debugging / Doc-Code Alignment**: Maintain `src/`/`tests/` (`code-builder`), debug failed runs (`senior-reviewer` -> `gpu-runner`/`code-builder`), or audit alignment across `docs/`, `models/`, and `src/` (`senior-reviewer`).
2. **Reuse & checkpoints**:
   - Never overwrite prior `experiments/<exp_id>/raw/<run_id>/` directories.
   - When resuming an interrupted loop, read `experiments/<exp_id>/loop_state.json` and continue from the next unexecuted round.

## Invoking `senior-reviewer`

Follow the primary read-only CLI and fallback/cross-check policy defined in `.agents/agents/senior-reviewer.md`. Never allow `senior-reviewer` to edit repository files directly; the orchestrator automatically passes its returned output to `scribe` to persist into `experiments/<exp_id>/design.md`, `experiments/<exp_id>/review.md`, or `reviews/<YYYY-MM-DD>_<topic>.md` (no manual intermediate step needed). For general review requests, anchor on `docs/direction.md` and enforce the Review Blacklist in `senior-reviewer.md` (actionable execution/decision impact only).

## Execution Flows by Track

### Track A — Onboarding
1. Delegate to `researcher` with `.agents/skills/when-onboarding-model-or-technique/SKILL.md`.
2. Optionally consult `senior-reviewer` on subtle loading or offload constraints.
3. Delegate to `scribe` to scaffold via `optrec init-model`, write `model_info.md` or `techniques/<tech>.md`, and run `optrec sync`.

### Track B — Single Verified Run
1. Confirm target GPU, model, and option combo with the user before GPU execution.
2. If code or recipe changes are needed, delegate to `code-builder` (local CPU) and pass `uv run pytest` first.
3. Delegate to `gpu-runner` with `.agents/skills/when-benchmarking-and-recording/SKILL.md` to audit, run, and capture `raw/<run_id>/`.
4. Invoke `senior-reviewer` to verify `raw/` consistency and recipe readiness.
5. Delegate to `scribe` with `.agents/skills/when-publishing-recipes-and-reports/SKILL.md` to save `review.md`, build `report.html`, run `optrec sync`, and update `overview.md` and `recipes/`.

### Track C — Automated Optimization Loop (Plan Gate -> Auto-Loop)
1. **Offline Design & Cross-Model Review**: Run `optrec init-exp`, have `researcher` (if needed) and one `senior-reviewer` model (`GPT` or `Carbon`, read-only) draft `design.md` (3-pillar plan: quantitative metrics, qualitative artifacts, task reference sanity bands, plus candidates and stop rules), run **Cross-Model Design Review** using the opposite model (`GPT` ↔ `Carbon`), and delegate to `scribe` to persist the final `experiments/<exp_id>/design.md` before the Plan Gate.
2. **Plan Gate**: Present `design.md` to the user and **wait for explicit approval** before invoking `gpu-runner`.
3. **Autonomous Loop**: Repeat until an **Auto-Loop Control Verdict** stops the loop (`stop_goal_met`, `stop_plateau`, `stop_budget_reached`, `stop_blocked`):
   - `code-builder` (only if code/recipe prep is needed) -> `gpu-runner` (execute round, save `raw/`, update `loop_state.json`) -> `senior-reviewer` (evaluate `raw/` and artifacts; emit Auto-Loop Control Verdict + next candidate, and when emitting any `stop_*` signal **also** emit the final **Evidence / Recipe Promotion Verdict**: `confirmed` | `refuted` | `uncertain`).
4. **Publish**: Delegate to `scribe` to write `review.md`, build `report.html`, sync SQLite/`models/index.md`, update `overview.md`, `recipes/` (only when the promotion verdict is `confirmed`), `issues.md` (via `optrec add-issue`), and report the final summary.

### Track D — Code / Debugging / Doc-Code Alignment
- **Code changes**: `code-builder` -> `uv run pytest` -> `senior-reviewer` (for non-trivial changes or Doc ↔ Design/Code alignment audit).
- **Debugging**: `senior-reviewer` diagnoses from `raw/` logs -> `code-builder` or `gpu-runner` applies fix -> `scribe` logs root cause via `optrec add-issue`.

## Error Handling & Escalation

- `gpu-runner` may retry once on a confirmed transient runtime error.
- After 2–3 repeated failures of the same class (OOM, kernel crash, quality collapse, test failure), stop retrying and escalate logs/configs to `senior-reviewer`.
- On hard external blockers (GPU unavailable, quota/auth failure, denied permission), halt immediately, save `loop_state.json`, and report to the user.
- Preserve failed runs (`status: "oom"` or `"error"`) in `raw/` without fabricating values.

## Git Ownership

Worker agents (`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`) must NOT run `git commit` or `git push`. Only the orchestrator commits and pushes upon user request after `optrec check-repo` passes.

## Test Scenarios

- **Normal flow (Track C)**: Draft `design.md` with stop rules -> user approves once -> `gpu-runner` executes rounds -> `senior-reviewer` issues `stop_goal_met` -> `scribe` publishes `report.html`, `review.md`, `overview.md`, and `recipes/`.
- **Error flow (Escalation & Fallback)**: `gpu-runner` hits repeated OOM -> orchestrator escalates to `senior-reviewer` -> if primary reviewer CLI is unavailable, orchestrator uses the configured fallback in `.agents/agents/senior-reviewer.md`, logs the fallback in `review.md`, and halts cleanly with `loop_state.json` preserved if blocked.
