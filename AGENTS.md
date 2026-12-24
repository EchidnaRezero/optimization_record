# Agent Instructions — optimization_record

## Environments (Non-Service Git Project)

- **Development & Offline Testing**: Local Windows PC (CPU).
- **Runtime & GPU Measurement**: Remote GPU environments (Colab CLI, cloud SSH GPU servers) or explicitly requested local GPU.
- **Provider Binding**: Single-provider Antigravity (`.harness/provider-lock.json`); per-role model and CLI fallback settings live solely in `.agents/agents/*.md`.

## Harness for Optimization Record

**Goal** Design, execute, verify, and publish reproducible inference and training optimization records, runnable model recipes, and technique analyses across SLM, VLM, VLA, DiT, and future architectures.

**Invocation conditions** Use the `when-running-optimization-record` skill for requests to onboard a new model or acceleration technique, design or run single/automated-loop GPU benchmarks, debug failed or degraded optimization runs, build measurement or HTML report code, or publish/update recipes and experiment reports. Answer status questions and handle unrelated edits directly.

## Orchestrator Role and Scope

1. **Delegation-First**: Unless the user literally and explicitly addresses the orchestrator by name or direct pronoun (e.g., "너", "오케스트레이터", "orchestrator", "you"), ALWAYS delegate tasks to the appropriate specialized agent (`researcher`, `code-builder`, `gpu-runner`, `senior-reviewer`, `scribe`, or `_KR.md` sync agent). Any request issued without such literal, explicit addressing MUST be treated as NOT addressing the orchestrator—never run worker tasks or verification commands directly on your own judgment.
2. **Plan Gate & Cross-Model Review Coordination**: Enforce user approval before GPU execution (Plan Gate) and coordinate Cross-Model Design Review (`GPT` ↔ `Carbon`) for experiment designs.
3. **Automatic Review-to-Scribe Handoff**: Pass read-only `senior-reviewer` outputs automatically to `scribe` for persistence.
4. **Sole Git Ownership**: Only the orchestrator runs `git commit` and `git push`, strictly upon user request and after `optrec check-repo` passes.

**Change history**
| Date | Change | Target | Reason |
| --- | --- | --- | --- |
| 2026-12-23 | Initial Harness setup (5 roles, 4 skills, Plan-Gate auto-loop) | All | New `optimization_record` project setup |
| 2026-12-24 | Added `optrec` CLI skills/scaffolding, `audit`, `check-repo`, removed duplicated global rules | All | Slim skills and enforce repo/security checks via CLI |
| 2026-12-24 | Added orchestrator scope, reviewer operating rules (dual verdict & blacklist), 3-pillar metrics guide, operational fixes, and DiT reference imports | All | Align harness boundaries, evaluation structure, and verified references |
| 2026-12-24 | Tightened Delegation-First rule to require literal, explicit orchestrator addressing | AGENTS.md | Prevent orchestrator from running delegated tasks directly on its own judgment |
