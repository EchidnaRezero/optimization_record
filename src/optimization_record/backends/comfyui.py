"""ComfyUI workflow plan builder with deterministic workflow hashing and custom-node provenance."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from ..schema import EngineInfo, engine_info
from . import ExecutionPlan


def workflow_sha256(workflow: dict[str, Any]) -> str:
    canonical = json.dumps(workflow, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def build_comfyui_plan(
    workflow: dict[str, Any] | str | Path,
    gpu: str,
    *,
    server_url: str = "http://127.0.0.1:8188",
    custom_nodes: list[dict[str, Any]] | None = None,
    engine: EngineInfo | None = None,
) -> ExecutionPlan:
    """Validate and package a ComfyUI workflow JSON into an offline ExecutionPlan."""
    if isinstance(workflow, (str, Path)):
        wf_data = json.loads(Path(workflow).read_text(encoding="utf-8"))
    else:
        wf_data = dict(workflow)
    if not isinstance(wf_data, dict) or not wf_data:
        raise ValueError("ComfyUI workflow must be a non-empty JSON object")

    return ExecutionPlan(
        backend_type="comfyui",
        gpu=gpu,
        engine=engine or engine_info("comfyui"),
        payload={
            "server_url": server_url,
            "workflow_sha256": workflow_sha256(wf_data),
            "custom_nodes": list(custom_nodes or []),
            "workflow": wf_data,
        },
        mode="inference",
    )
