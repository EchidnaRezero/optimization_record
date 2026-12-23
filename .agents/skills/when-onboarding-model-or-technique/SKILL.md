---
name: when-onboarding-model-or-technique
description: "When a user or orchestrator needs to document a new model architecture's loading constraints (model_info.md) or analyze an optimization technique, custom node, or engine fork (techniques/<tech>.md) before running GPU benchmarks, follow this procedure. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or publishing verified run reports (use when-publishing-recipes-and-reports)."
---

# When Onboarding Model or Technique

Collect verified loading constraints and technique mechanics before GPU execution, using `optrec` CLI scaffolding rather than hand-building boilerplate.

## 1. Check Existing Catalog & Audit First

```cmd
uv run optrec query --target models --db local/runs.sqlite
uv run optrec audit --hf <owner/repo> [--revision <sha>]
```

- Prefer `.safetensors` or `.gguf` over pickle formats (`.pkl`/`.bin`). Record the audited commit SHA (`revision`).
- If a supply-chain or security risk is found, log it via `uv run optrec add-issue <key> --category security ...`.

## 2. Scaffold & Fill Model Info (`models/<key>/`)

```cmd
uv run optrec init-model <model_key> --model-id <canonical_id> --arch <slm|vlm|vla|dit|custom> --tags <t1,t2>
```

Fill `models/<model_key>/model_info.md` with primary-source facts only (architecture size, max context/resolution, required library versions, `trust_remote_code`, special offload modules, parsers, external weight URLs + commit SHAs). Mark untested combos as `unverified_ref`.

## 3. Document Techniques (`techniques/<tech_id>.md`)

Document mechanism category (`quantization`, `attention_kernel`, `caching_or_skip`, `offload`, `compilation`, `parallelism`, `custom_kernel`, `other`), internal algorithm/code path, repo + commit SHA, sensitivity conditions, and known conflicts.

## 4. Hand Off

- `researcher` stays read-only and returns structured findings; `scribe` runs `init-model` and writes the docs.
- Run `uv run optrec sync` after onboarding so `models/index.md` updates automatically.
