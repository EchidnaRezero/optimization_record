"""Generic CLI execution plan builder (llama.cpp, Strata, custom binaries, torchrun)."""

from __future__ import annotations

from ..schema import EngineInfo, engine_info
from . import ExecutionPlan


def build_cli_plan(
    argv: list[str],
    gpu: str,
    *,
    engine_name: str = "cli",
    engine: EngineInfo | None = None,
    env: dict[str, str] | None = None,
    mode: str = "inference",
) -> ExecutionPlan:
    """Create a reproducible CLI execution plan for inference or training commands."""
    if not argv or not argv[0].strip():
        raise ValueError("argv must contain a non-empty executable")
    return ExecutionPlan(
        backend_type="cli_runner",
        gpu=gpu,
        engine=engine or engine_info(engine_name),
        argv=list(argv),
        env=dict(env or {}),
        mode=mode,
    )
