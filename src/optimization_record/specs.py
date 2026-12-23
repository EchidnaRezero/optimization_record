"""Architecture-agnostic model specifications without external adapter coupling."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ModelSpec:
    """Declarative loading and serving metadata for any model architecture."""

    model_id: str
    architecture_family: str = "slm"
    trust_remote_code: bool = False
    generation_config: str = "auto"
    reasoning_parser: str | None = None
    tool_call_parser: str | None = None
    cpu_offload: tuple[str, ...] = ()
    version_requirements: dict[str, str] = field(default_factory=dict)
    extra: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_json(cls, path: str | Path) -> "ModelSpec":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if "cpu_offload" in data:
            data["cpu_offload"] = tuple(data["cpu_offload"])
        return cls(**data)


BUILTIN_MODEL_SPECS: dict[str, ModelSpec] = {
    "Qwen/Qwen4-35B-A3B-FP8": ModelSpec(
        model_id="Qwen/Qwen4-35B-A3B-FP8",
        architecture_family="slm",
        trust_remote_code=True,
        generation_config="auto",
        reasoning_parser="qwen4",
        tool_call_parser="qwen3_coder",
        cpu_offload=("ngram_embedding",),
        version_requirements={"vllm": "nightly/qwen4", "transformers": ">=4.52"},
    ),
    "Qwen/Qwen3.5-9B": ModelSpec(
        model_id="Qwen/Qwen3.5-9B",
        architecture_family="slm",
        trust_remote_code=False,
        generation_config="auto",
        reasoning_parser=None,
        tool_call_parser=None,
    ),
}


def load_model_spec(model_id: str, *, registry: dict[str, ModelSpec] | None = None) -> ModelSpec:
    """Look up a registered ModelSpec by canonical ID or unique short name."""
    source = registry if registry is not None else BUILTIN_MODEL_SPECS
    if model_id in source:
        return source[model_id]
    if "/" not in model_id:
        matches = [spec for key, spec in source.items() if key.rsplit("/", 1)[-1] == model_id]
        if len(matches) == 1:
            return matches[0]
    raise KeyError(f"Unknown model spec: {model_id}")
