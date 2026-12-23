"""ComfyUI workflow execution runner with history polling and artifact capture."""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any, Callable

from ..backends import ExecutionPlan
from ..probes import HardwareProbe
from ..schema import ArtifactRef, RunRecord, TechniqueEntry

_OOM_RE = re.compile(
    r"(out[\s_-]*of[\s_-]*memory|outofmemoryerror|cuda[\s_-]*oom|cublas_status_alloc_failed|\boom\b)",
    re.IGNORECASE,
)


def _classify_error_status(message: str) -> str:
    return "oom" if _OOM_RE.search(message) else "error"


def _format_exception(exc: Exception) -> str:
    detail = ""
    if isinstance(exc, urllib.error.HTTPError):
        try:
            body = exc.read().decode("utf-8", errors="replace").strip()
            if body:
                detail = f" — {body[:500]}"
        except Exception:
            pass
    return f"{type(exc).__name__}: {exc}{detail}"


def _extract_comfyui_error(status_info: dict[str, Any]) -> str | None:
    if not isinstance(status_info, dict) or not status_info:
        return None
    messages = status_info.get("messages") or []
    error_parts: list[str] = []
    for msg in messages:
        if isinstance(msg, (list, tuple)) and msg:
            event = str(msg[0])
            payload = msg[1] if len(msg) > 1 else None
            if event in ("execution_error", "execution_interrupted") or "error" in event.lower():
                if isinstance(payload, dict):
                    parts = []
                    if payload.get("node_type") or payload.get("node_id"):
                        node_desc = f"{payload.get('node_type', '')}#{payload.get('node_id', '')}".strip("#")
                        if node_desc:
                            parts.append(node_desc)
                    exc_type = payload.get("exception_type")
                    exc_msg = payload.get("exception_message") or payload.get("message")
                    if exc_type and exc_msg:
                        parts.append(f"{exc_type}: {exc_msg}")
                    elif exc_msg:
                        parts.append(str(exc_msg))
                    elif exc_type:
                        parts.append(str(exc_type))
                    else:
                        parts.append(json.dumps(payload, ensure_ascii=False))
                    error_parts.append(" ".join(parts))
                elif payload is not None:
                    error_parts.append(f"{event}: {payload}")
                else:
                    error_parts.append(event)
        elif isinstance(msg, dict) and any(k in msg for k in ("exception_message", "error", "exception_type")):
            error_parts.append(json.dumps(msg, ensure_ascii=False))

    if error_parts:
        return "; ".join(error_parts)

    status_str = status_info.get("status_str")
    completed = status_info.get("completed")
    if status_str is not None and str(status_str).lower() != "success":
        return f"ComfyUI execution failed (status_str={status_str}, completed={completed})"
    if completed is False:
        return "ComfyUI execution did not complete (completed=False)"
    return None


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
    execution_scope: str = "pipeline",
    techniques: list[TechniqueEntry] | None = None,
    poll_interval_s: float = 0.5,
    timeout_s: float = 600.0,
    download_outputs: bool = True,
    require_outputs: bool = True,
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
    status = "ok"
    error_message: str | None = None

    with HardwareProbe() as probe:
        try:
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
        except Exception as exc:
            error_message = _format_exception(exc)
            status = _classify_error_status(error_message)

    assert probe.summary is not None
    if status == "ok":
        hist_err = _extract_comfyui_error(history_entry.get("status") or {})
        if hist_err is not None:
            error_message = hist_err
            status = _classify_error_status(hist_err)

    outputs = history_entry.get("outputs") or {}
    image_entries: list[tuple[str, int, dict[str, Any]]] = []
    if isinstance(outputs, dict):
        for node_id, node_out in outputs.items():
            if not isinstance(node_out, dict):
                continue
            for idx, img in enumerate(node_out.get("images") or []):
                image_entries.append((str(node_id), idx, img))
    output_image_count = len(image_entries)
    if status == "ok" and require_outputs and output_image_count == 0:
        status = "error"
        error_message = "ComfyUI workflow completed with 0 output images"

    if status == "ok" and out_path and download_outputs and image_entries:
        art_dir = out_path / "artifacts"
        art_dir.mkdir(parents=True, exist_ok=True)
        try:
            for node_id, idx, img in image_entries:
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
        except Exception as exc:
            error_message = _format_exception(exc)
            status = _classify_error_status(error_message)

    metrics: dict[str, Any] = {
        "output_image_count": output_image_count,
    }
    if status == "ok" and output_image_count > 0:
        metrics["seconds_per_image"] = round((probe.summary.wall_time_ms / 1000.0) / output_image_count, 3)

    record = RunRecord(
        model_id=model_id,
        engine=plan.engine,
        gpu=plan.gpu,
        latency_ms=probe.summary.wall_time_ms,
        architecture_family=architecture_family,
        mode="inference",
        backend_type="comfyui",
        record_level=record_level,
        status=status,
        execution_scope=execution_scope,
        run_id=run_id,
        baseline_run_id=baseline_run_id,
        techniques=list(techniques or []),
        options={
            "server_url": server_url,
            "workflow_sha256": plan.payload.get("workflow_sha256"),
            "custom_nodes": plan.payload.get("custom_nodes", []),
        },
        metrics=metrics,
        artifacts=artifacts,
        peak_gpu_memory_mib=probe.summary.peak_gpu_memory_mib,
        peak_cpu_memory_mib=probe.summary.peak_cpu_memory_mib,
        gpu_utilization_pct=probe.summary.gpu_utilization_pct,
        error_message=error_message,
    )
    if out_path:
        record.save(out_path / "run_record.json")
    return record
