"""Build a vLLM launch plan without starting a server or importing vLLM."""

from __future__ import annotations

from pathlib import PurePosixPath

from ..schema import EngineInfo, engine_info
from ..specs import ModelSpec
from . import ExecutionPlan


def kv_cache_dtype(gpu: str) -> str:
    name = gpu.upper().replace("_", " ").replace("-", " ")
    if name == "G4" or any(s in name for s in ("BLACKWELL", "RTX PRO 6000", "B200", "B300", "B100")):
        return "nvfp4"
    if "H100" in name or "H200" in name:
        return "fp8"
    return "auto"


def build_serve_plan(
    spec: ModelSpec,
    gpu: str,
    *,
    max_num_seqs: int = 8,
    gpu_memory_utilization: float = 0.90,
    cache_root: str = "/workspace/.cache",
    engine: EngineInfo | None = None,
    extra_args: list[str] | None = None,
) -> ExecutionPlan:
    """Build an offline vLLM serve plan. Pass target engine metadata explicitly when remote."""
    if max_num_seqs < 1:
        raise ValueError("max_num_seqs must be positive")
    if not 0 < gpu_memory_utilization <= 1.0:
        raise ValueError("gpu_memory_utilization must be in (0, 1]")

    root = PurePosixPath(cache_root)
    env = {
        "FLASHINFER_WORKSPACE_BASE": str(root / "flashinfer"),
        "TRITON_CACHE_DIR": str(root / "triton"),
        "MAX_NUM_SEQS": str(max_num_seqs),
    }
    dtype = kv_cache_dtype(gpu)
    argv = [
        "vllm", "serve", spec.model_id,
        "--host", "127.0.0.1", "--port", "8000",
        "--max-num-seqs", env["MAX_NUM_SEQS"],
        "--gpu-memory-utilization", f"{gpu_memory_utilization:.2f}",
        "--generation-config", spec.generation_config,
        "--seed", "42",
    ]
    if spec.trust_remote_code:
        argv.append("--trust-remote-code")
    if spec.reasoning_parser:
        argv.extend(["--reasoning-parser", spec.reasoning_parser])
    if spec.tool_call_parser:
        argv.extend(["--enable-auto-tool-choice", "--tool-call-parser", spec.tool_call_parser])
    if dtype != "auto":
        argv.extend(["--kv-cache-dtype", dtype])
    if spec.reasoning_parser == "qwen4":
        if dtype != "auto":
            argv.extend(["--attention-config.indexer_kv_dtype", "fp8"])
        argv.extend([
            "--safetensors-load-strategy=prefetch",
            "--disable-flashinfer-autotune",
            "--no-enable-prefix-caching",
        ])
    if extra_args:
        argv.extend(extra_args)

    return ExecutionPlan(
        backend_type="http_server",
        gpu=gpu,
        engine=engine or engine_info("vllm"),
        argv=argv,
        env=env,
        mode="inference",
    )
