"""OpenAI-compatible HTTP server benchmark runner (vLLM, SGLang, llama-server)."""

from __future__ import annotations

import concurrent.futures
import json
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from ..probes import HardwareProbe
from ..schema import EngineInfo, RunRecord, TechniqueEntry, engine_info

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


@dataclass(frozen=True)
class ChatResult:
    content: str
    elapsed_ms: float
    prompt_tokens: int = 0
    completion_tokens: int = 0
    reasoning_tokens: int | None = None
    finish_reason: str | None = None


def send_chat_completion(
    base_url: str,
    model_id: str,
    messages: list[dict[str, Any]],
    *,
    extra_body: dict[str, Any] | None = None,
    timeout: float = 600.0,
) -> ChatResult:
    """Send one OpenAI-compatible /v1/chat/completions request using stdlib urllib."""
    endpoint = base_url.rstrip("/")
    if not endpoint.endswith("/v1"):
        endpoint += "/v1"
    payload = {"model": model_id, "messages": messages, **(extra_body or {})}
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        f"{endpoint}/chat/completions",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.load(resp)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    choice = data["choices"][0]
    usage = data.get("usage") or {}
    details = usage.get("completion_tokens_details") or {}
    reasoning = details.get("reasoning_tokens")
    if reasoning is None and "reasoning_tokens" in usage:
        reasoning = usage["reasoning_tokens"]
    return ChatResult(
        content=choice.get("message", {}).get("content") or "",
        elapsed_ms=round(elapsed_ms, 3),
        prompt_tokens=int(usage.get("prompt_tokens") or 0),
        completion_tokens=int(usage.get("completion_tokens") or 0),
        reasoning_tokens=int(reasoning) if reasoning is not None else None,
        finish_reason=choice.get("finish_reason"),
    )


def run_http_benchmark(
    base_url: str,
    model_id: str,
    gpu: str,
    requests_list: list[list[dict[str, Any]]],
    *,
    engine: EngineInfo | None = None,
    concurrency: int = 1,
    extra_body: dict[str, Any] | None = None,
    architecture_family: str = "slm",
    record_level: str = "verified_run",
    run_id: str | None = None,
    baseline_run_id: str | None = None,
    techniques: list[TechniqueEntry] | None = None,
    options: dict[str, Any] | None = None,
    out_dir: str | Path | None = None,
    complete_fn: Callable[..., ChatResult] = send_chat_completion,
) -> tuple[RunRecord, list[ChatResult]]:
    """Run a batch of chat requests under HardwareProbe with atomic per-item checkpoints."""
    if not requests_list:
        raise ValueError("requests_list must be non-empty")
    if concurrency < 1:
        raise ValueError("concurrency must be positive")

    results: list[ChatResult | None] = [None] * len(requests_list)
    checkpoint_path = Path(out_dir) / "responses.json" if out_dir else None
    if checkpoint_path:
        checkpoint_path.parent.mkdir(parents=True, exist_ok=True)

    def _save_checkpoint() -> None:
        if not checkpoint_path:
            return
        tmp = checkpoint_path.with_suffix(".json.tmp")
        serial = [
            {
                "index": i,
                "elapsed_ms": r.elapsed_ms,
                "prompt_tokens": r.prompt_tokens,
                "completion_tokens": r.completion_tokens,
                "reasoning_tokens": r.reasoning_tokens,
                "finish_reason": r.finish_reason,
                "content": r.content,
            }
            for i, r in enumerate(results)
            if r is not None
        ]
        tmp.write_text(json.dumps(serial, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        tmp.replace(checkpoint_path)

    errors: list[tuple[int, str]] = []
    with HardwareProbe() as probe:
        if concurrency == 1:
            for idx, messages in enumerate(requests_list):
                try:
                    results[idx] = complete_fn(base_url, model_id, messages, extra_body=extra_body)
                    _save_checkpoint()
                except Exception as exc:
                    errors.append((idx, _format_exception(exc)))
                    break
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
                future_map = {
                    pool.submit(complete_fn, base_url, model_id, messages, extra_body=extra_body): idx
                    for idx, messages in enumerate(requests_list)
                }
                for fut in concurrent.futures.as_completed(future_map):
                    idx = future_map[fut]
                    try:
                        results[idx] = fut.result()
                        _save_checkpoint()
                    except Exception as exc:
                        errors.append((idx, _format_exception(exc)))
                        for pending in future_map:
                            pending.cancel()

    done: list[ChatResult] = [r for r in results if r is not None]
    assert probe.summary is not None
    total_in = sum(r.prompt_tokens for r in done)
    total_out = sum(r.completion_tokens for r in done)
    reasoning_vals = [r.reasoning_tokens for r in done if r.reasoning_tokens is not None]
    total_reasoning = sum(reasoning_vals) if done and len(reasoning_vals) == len(done) else None
    wall_ms = max(probe.summary.wall_time_ms, sum(r.elapsed_ms for r in done) if concurrency == 1 else probe.summary.wall_time_ms)
    tok_per_s = round(1000.0 * total_out / wall_ms, 2) if wall_ms > 0 and total_out > 0 else 0.0
    finish_reason = "length" if any(r.finish_reason == "length" for r in done) else (done[-1].finish_reason if done else None)

    metrics: dict[str, Any] = {
        "sample_count": len(done),
    }
    if done:
        metrics["tok_per_s"] = tok_per_s
        metrics["mean_request_ms"] = round(sum(r.elapsed_ms for r in done) / len(done), 2)

    if errors:
        errors.sort(key=lambda item: item[0])
        error_message: str | None = "; ".join(f"req[{idx}]: {msg}" for idx, msg in errors)
        status = "oom" if any(_classify_error_status(msg) == "oom" for _, msg in errors) else "error"
        metrics["failed_count"] = len(errors)
    else:
        error_message = None
        status = "ok"

    record = RunRecord(
        model_id=model_id,
        engine=engine or engine_info("vllm"),
        gpu=gpu,
        latency_ms=round(wall_ms, 3),
        architecture_family=architecture_family,
        mode="inference",
        backend_type="http_server",
        record_level=record_level,
        status=status,
        run_id=run_id,
        baseline_run_id=baseline_run_id,
        techniques=list(techniques or []),
        options={"base_url": base_url, "concurrency": concurrency, **(options or {})},
        metrics=metrics,
        batch_size=concurrency,
        input_tokens=total_in,
        output_tokens=total_out,
        reasoning_tokens=total_reasoning,
        finish_reason=finish_reason,
        peak_gpu_memory_mib=probe.summary.peak_gpu_memory_mib,
        peak_cpu_memory_mib=probe.summary.peak_cpu_memory_mib,
        gpu_utilization_pct=probe.summary.gpu_utilization_pct,
        error_message=error_message,
    )
    if out_dir:
        record.save(Path(out_dir) / "run_record.json")
    return record, done
