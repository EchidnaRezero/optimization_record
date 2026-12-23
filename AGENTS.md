# Agent Instructions — optimization_record

## Environments (Non-Service Git Project)

- **Development & Offline Testing**: Local Windows PC (CPU), Python managed with `uv` in a project-local environment. Run only environment-independent checks (schema, plan builder, store, report generator, unit tests) locally.
- **Runtime & GPU Measurement**: Remote GPU environments (Google Colab via Colab CLI, cloud GPU servers via SSH) or local GPU only when explicitly approved. Do not run GPU-dependent workloads or download multi-GB models locally without approval.
- **Provider Binding**: Single-provider Antigravity (`.harness/provider-lock.json`), with `senior-reviewer` invoking read-only Codex CLI (`gpt-6.3-astra`, high) as primary and `Gemini Carbon (High)` as fallback/cross-check.

## Harness for Optimization Record

**Goal** Design, execute, verify, and publish reproducible inference and training optimization records, runnable model recipes, and technique analyses across SLM, VLM, VLA, DiT, and future architectures.

**Invocation conditions** Use the `when-running-optimization-record` skill for requests to onboard a new model or acceleration technique, design or run single/automated-loop GPU benchmarks, debug failed or degraded optimization runs, build measurement or HTML report code, or publish/update recipes and experiment reports. Answer status questions and handle unrelated edits directly.

**Change history**
| Date | Change | Target | Reason |
| --- | --- | --- | --- |
| 2026-12-23 | Initial Harness setup (5 roles, 4 skills, Plan-Gate auto-loop) | All | New `optimization_record` project setup |
