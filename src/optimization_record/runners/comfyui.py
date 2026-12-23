"""ComfyUI workflow execution runner with history polling and artifact capture."""

from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Callable

from ..backends import ExecutionPlan
from ..probes import HardwareProbe
from ..schema import ArtifactRef, RunRecord, TechniqueEntry


def _http_json(url: str, *, data: dict[str, Any] | None = None, timeout: float = 60.0) -> dict[str, Any]:
    body = json.dumps(data, ensure_ascii=False).encode("utf-8") if data is not None else None
    headers = {"Content-Type": "application/json"} if body is not None else {}
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def _http_bytes(url: str, *, timeout: float = 60.0) -> bytes:
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return resp.read()


def run_comfyui_workflow(
    plan: ExecutionPlan,
    model_id: str,
    *,
    out_dir: str | Path | None = None,
    run_id: str | None = None,
    baseline_run_id: str | None = None,
    architecture_family: str = "dit",
    record_level: str = "verified_run",
    techniques: list[TechniqueEntry] | None = None,
    poll_interval_s: float = 0.5,
    timeout_s: float = 600.0,
    download_outputs: bool = True,
    http_json_fn: Callable[..., dict[str, Any]] = _http_json,
    http_bytes_fn: Callable[..., bytes] = _http_bytes,
) -> RunRecord:
    """Submit a ComfyUI ExecutionPlan, wait for completion, and save RunRecord + artifacts."""
    if plan.backend_type != "comfyui":
        raise ValueError(f"Expected comfyui ExecutionPlan, got {plan.backend_type}")
    server_url = str(plan.payload["server_url"]).rstrip("/")
    workflow = plan.payload["workflow"]
    client_id = uuid.uuid4().hex

    out_path = Path(out_dir) if out_dir else None
    if out_path:
        plan.save_snapshot(out_path / "plan.json")

    artifacts: list[ArtifactRef] = []
    history_entry: dict[str, Any] = {}

    with HardwareProbe() as probe:
        queued = http_json_fn(f"{server_url}/prompt", data={"prompt": workflow, "client_id": client_id})
        prompt_id = queued["prompt_id"]
        deadline = time.monotonic() + timeout_s
        while True:
            hist = http_json_fn(f"{server_url}/history/{prompt_id}")
            if prompt_id in hist:
                history_entry = hist[prompt_id]
                break
            if time.monotonic() > deadline:
                raise TimeoutError(f"ComfyUI prompt {prompt_id} timed out after {timeout_s}s")
            time.sleep(poll_interval_s)

    assert probe.summary is not None
    outputs = history_entry.get("outputs") or {}
    if out_path and download_outputs:
        art_dir = out_path / "artifacts"
        art_dir.mkdir(parents=True, exist_ok=True)
        for node_id, node_out in outputs.items():
            for idx, img in enumerate(node_out.get("images") or []):
                filename = img["filename"]
                query = urllib.parse.urlencode({
                    "filename": filename,
                    "subfolder": img.get("subfolder", ""),
                    "type": img.get("type", "output"),
                })
                raw_bytes = http_bytes_fn(f"{server_url}/view?{query}")
                local_name = f"node{node_id}_{idx}_{Path(filename).name}"
                (art_dir / local_name).write_bytes(raw_bytes)
                artifacts.append(
                    ArtifactRef(
                        kind="image",
                        label=f"node{node_id}_{idx}",
                        path=f"artifacts/{local_name}",
                        group="quality",
                    )
                )

    elapsed_s = round(probe.summary.wall_time_ms / 1000.0, 3)
    record = RunRecord(
        model_id=model_id,
        engine=plan.engine,
        gpu=plan.gpu,
        latency_ms=probe.summary.wall_time_ms,
        architecture_family=architecture_family,
        mode="inference",
        backend_type="comfyui",
        record_level=record_level,
        status="ok",
        run_id=run_id,
        baseline_run_id=baseline_run_id,
        techniques=list(techniques or []),
        options={
            "server_url": server_url,
            "workflow_sha256": plan.payload.get("workflow_sha256"),
            "custom_nodes": plan.payload.get("custom_nodes", []),
        },
        metrics={
            "seconds_per_image": elapsed_s,
            "output_image_count": len(artifacts),
        },
        artifacts=artifacts,
        peak_gpu_memory_mib=probe.summary.peak_gpu_memory_mib,
        peak_cpu_memory_mib=probe.summary.peak_cpu_memory_mib,
        gpu_utilization_pct=probe.summary.gpu_utilization_pct,
    )
    if out_path:
        record.save(out_path / "run_record.json")
    return record
