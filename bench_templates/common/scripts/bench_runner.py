"""Common quantitative benchmark runner using HardwareProbe and StageRecorder.

Measures first-run vs steady-state repeat timings (3-run rule), stage checkpoints
(ms, peak VRAM, peak Host RAM), and NVML hardware utilization / PCIe / power probes,
then writes a schema-validated `run.json` under `experiments/<exp_id>/raw/<run_id>/`.
"""

from __future__ import annotations

import argparse
import importlib
import statistics
import subprocess
import time
from pathlib import Path
from typing import Any, Callable

from optimization_record.hub import load_benchmarks
from optimization_record.probes import HardwareProbe, StageRecorder
from optimization_record.schema import (
    QualityResult,
    RunRecord,
    RuntimeInfo,
    StageSample,
    WeightsInfo,
)


def _load_callable(spec: str) -> Callable[[StageRecorder, int], dict[str, Any] | None]:
    if ":" not in spec:
        raise ValueError(f"--target must use 'module:func' format, got {spec!r}")
    mod_name, func_name = spec.split(":", 1)
    mod = importlib.import_module(mod_name)
    fn = getattr(mod, func_name)
    if not callable(fn):
        raise TypeError(f"{spec!r} is not callable")
    return fn


def run_benchmark(
    *,
    repo_root: Path,
    benchmark_id: str,
    exp_id: str,
    run_id: str,
    model_key: str,
    gpu: str,
    runtime_name: str,
    runtime_version: str | None = None,
    checkpoint: str | None = None,
    quant: str | None = None,
    weights_format: str | None = None,
    techniques: list[str] | None = None,
    outcome: str = "baseline",
    repeats: int = 3,
    cmd: str | None = None,
    target_fn: Callable[[StageRecorder, int], dict[str, Any] | None] | None = None,
    dry_run: bool = False,
    note: str = "",
) -> Path:
    benchmarks = load_benchmarks(repo_root)
    if benchmark_id not in benchmarks:
        raise KeyError(f"Unknown benchmark template {benchmark_id!r}; available: {sorted(benchmarks)}")
    bm = benchmarks[benchmark_id]
    n_runs = max(1, repeats)

    iter_ms: list[float] = []
    extra_metrics: dict[str, Any] = {}
    last_stages: dict[str, StageSample] = {}

    with HardwareProbe(poll_interval_s=0.1) as probe:
        for i in range(n_runs):
            rec = StageRecorder()
            t0 = time.perf_counter()
            if dry_run:
                for st in bm.stages:
                    with rec.stage(st):
                        time.sleep(0.002)
            elif target_fn is not None:
                ret = target_fn(rec, i)
                if isinstance(ret, dict):
                    extra_metrics.update(ret)
            elif cmd:
                stage_name = bm.stages[-1] if bm.stages else "run"
                with rec.stage(stage_name):
                    subprocess.run(cmd, shell=True, check=True)
            else:
                raise ValueError("Provide one of --cmd, --target module:func, or --dry-run")
            iter_ms.append((time.perf_counter() - t0) * 1000.0)
            last_stages = {
                k: (v if isinstance(v, StageSample) else StageSample(**v))
                for k, v in rec.stages.items()
            }
    summary = probe.summary

    first_ms = round(iter_ms[0], 2)
    steady = iter_ms[1:] if len(iter_ms) > 1 else iter_ms
    repeat_ms = round(statistics.median(steady), 2)

    metrics: dict[str, Any] = {
        "first_ms": first_ms,
        "repeat_ms": repeat_ms,
    }
    if summary is not None:
        if summary.peak_gpu_memory_mib is not None:
            metrics["peak_vram_gib"] = round(summary.peak_gpu_memory_mib / 1024.0, 2)
        if summary.peak_cpu_memory_mib is not None:
            metrics["peak_ram_gib"] = round(summary.peak_cpu_memory_mib / 1024.0, 2)
        if summary.gpu_utilization_pct is not None:
            metrics["gpu_util_pct"] = summary.gpu_utilization_pct
        if summary.mem_utilization_pct is not None:
            metrics["mem_utilization_pct"] = summary.mem_utilization_pct
        if summary.pcie_rx_mbs is not None:
            metrics["pcie_rx_mbs"] = summary.pcie_rx_mbs
        if summary.pcie_tx_mbs is not None:
            metrics["pcie_tx_mbs"] = summary.pcie_tx_mbs
        if summary.power_w is not None:
            metrics["power_w"] = summary.power_w

    metrics.update(extra_metrics)

    # Populate primary metric fallback for timing templates if caller did not set it directly
    pm_key = bm.primary_metric.key
    if pm_key not in metrics:
        if pm_key == "s_per_img":
            metrics[pm_key] = round(repeat_ms / 1000.0, 4)
        elif pm_key == "s_per_fwd":
            metrics[pm_key] = round(repeat_ms / 1000.0, 4)
        elif pm_key == "step_ms":
            metrics[pm_key] = repeat_ms

    weights = None
    if checkpoint or quant or weights_format:
        weights = WeightsInfo(
            checkpoint=checkpoint or model_key,
            quant=quant or "unknown",
            format=weights_format or "unknown",
        )

    record = RunRecord(
        run_id=run_id,
        model_key=model_key,
        gpu=gpu,
        benchmark_id=benchmark_id,
        runtime=RuntimeInfo(name=runtime_name, version=runtime_version),
        status="ok",
        outcome=outcome,
        weights=weights,
        techniques=list(techniques or []),
        metrics=metrics,
        stages=last_stages,
        quality=QualityResult(verdict="unverified"),
        note=note or f"Measured via common bench_runner ({n_runs} runs)",
    )
    out_path = repo_root / "experiments" / exp_id / "raw" / run_id / "run.json"
    return record.save(out_path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Common quantitative benchmark runner for optimization_record")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--bench", required=True, help="Benchmark template ID (e.g. t2i_default, d2_kernel_micro)")
    parser.add_argument("--exp", required=True, help="Experiment ID under experiments/")
    parser.add_argument("--run-id", required=True, help="Run ID under experiments/<exp>/raw/")
    parser.add_argument("--model-key", required=True, help="Model key")
    parser.add_argument("--gpu", required=True, help="GPU label")
    parser.add_argument("--runtime", required=True, help="Runtime name (e.g. comfyui, vllm, pytorch)")
    parser.add_argument("--runtime-version", default=None)
    parser.add_argument("--checkpoint", default=None)
    parser.add_argument("--quant", default=None)
    parser.add_argument("--weights-format", default=None)
    parser.add_argument("--technique", action="append", default=[])
    parser.add_argument("--outcome", default="baseline")
    parser.add_argument("--repeats", type=int, default=3, help="Number of runs (run 1=first_ms, runs 2..N=repeat_ms)")
    parser.add_argument("--cmd", default=None, help="Shell command to execute per iteration")
    parser.add_argument("--target", default=None, help="Python callable 'module:func' taking (StageRecorder, iter_idx)")
    parser.add_argument("--dry-run", action="store_true", help="Run lightweight CPU no-op stages for verification")
    parser.add_argument("--note", default="")
    args = parser.parse_args(argv)

    target_fn = _load_callable(args.target) if args.target else None
    out = run_benchmark(
        repo_root=Path(args.root).resolve(),
        benchmark_id=args.bench,
        exp_id=args.exp,
        run_id=args.run_id,
        model_key=args.model_key,
        gpu=args.gpu,
        runtime_name=args.runtime,
        runtime_version=args.runtime_version,
        checkpoint=args.checkpoint,
        quant=args.quant,
        weights_format=args.weights_format,
        techniques=args.technique,
        outcome=args.outcome,
        repeats=args.repeats,
        cmd=args.cmd,
        target_fn=target_fn,
        dry_run=args.dry_run,
        note=args.note,
    )
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
