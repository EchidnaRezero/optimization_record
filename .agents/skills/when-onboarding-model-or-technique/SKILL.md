---
name: when-onboarding-model-or-technique
description: "When a user or orchestrator needs to document a new model architecture's loading constraints (model_info.md) or analyze an optimization technique, custom node, or engine fork (techniques/<tech>.md) before running GPU benchmarks, follow this procedure. Do not use for running GPU benchmarks (use when-benchmarking-and-recording) or publishing verified run reports (use when-publishing-recipes-and-reports)."
---

# When Onboarding Model or Technique

Collect reliable, reusable technical facts about a new model or acceleration technique so downstream projects and future benchmark runs do not repeat web searches or stumble over hidden loading requirements.

## 1. Check Existing Records First

- For models: inspect `models/<model_id>/model_info.md`, `overview.md`, and `issues.md` if they exist.
- For techniques: inspect `techniques/<tech_id>.md` and `docs/reference/` if they exist.
- Avoid duplicating verified facts; focus on missing constraints, version updates, or new forks.

## 2. Investigate Models (`model_info.md`)

Gather and verify from primary sources (model card, `config.json`, modeling code, official engine release notes):
1. **Identity & Architecture**: model ID, architecture family (`slm`, `vlm`, `vla`, `dit`, `custom`), total vs active parameters (Dense/MoE), context/resolution defaults.
2. **Loading & Memory Constraints**: minimum library versions (`transformers`, `vllm`, `diffusers`, `torch`, etc.), `trust_remote_code` requirement, special modules needing CPU offload or special dtype (e.g., PLE/ngram embeddings, vision encoder, VAE, text encoder).
3. **Engine & Parser Requirements**: required reasoning/tool parsers, special flags, known incompatible flags (e.g., prefix caching conflicts).
4. **Security & Supply-Chain Pre-Check**: Prefer `.safetensors` or `.gguf` weights over pickle formats (`.pkl`/`.bin`). Run `uv run optrec audit --hf <owner/repo>` (or `uv run optrec audit <local_dir>`) to check `.py` (`--trust-remote-code`) and `tokenizer_config.json` (`chat_template`), record the verified commit SHA (`revision`), and flag any reported supply-chain compromise for `models/<model_id>/issues.md`.
5. **Candidate Community Combos**: list realistic GPU-sized combinations (e.g., L4 24GB, A100 40GB, H100 80GB) explicitly tagged as **`unverified_ref`** until measured.

## 3. Investigate Techniques (`techniques/<tech_id>.md`)

Look past wrapper names (such as a ComfyUI custom node name) to document the underlying mechanism:
1. **Mechanism Category**: assign one of the stable axes (`quantization`, `attention_kernel`, `caching_or_skip`, `offload`, `compilation`, `parallelism`, `custom_kernel`, `other`).
2. **Internal Behavior**: what computation or memory transfer it reduces, where in the forward/sampling/training pass it intervenes, and what approximations it makes.
3. **Provenance**: exact repository URL, commit SHA or release tag, and key configurable parameters.
4. **Expected Tradeoffs & Conflicts**: conditions where speedup grows vs degrades (batch size, resolution, step count, GPU architecture), quality failure modes, and known conflicts with other techniques.

## 4. Hand Off for Writing

- `researcher` stays read-only and returns the structured findings to the orchestrator.
- `scribe` writes `models/<model_id>/model_info.md` (strictly separated from `recipes/`) or `techniques/<tech_id>.md`, keeping every untested combination explicitly labeled `unverified_ref` with source links and check dates.

## Completion Criteria

- All claims include primary source URLs/commits and check dates.
- Unverified community combinations are clearly separated from verified measurements.
- Unknowns that require actual GPU execution are listed explicitly for `design.md`.
