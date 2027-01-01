"""Offline CPU tests for dynamic report rendering and common bench_runner."""

from __future__ import annotations

import importlib.util
import shutil
import tempfile
from pathlib import Path

from optimization_record.report_md import render_experiment_report_md
from optimization_record.schema import (
    BenchmarkSpec,
    ExperimentSpec,
    PrimaryMetricSpec,
    QualityResult,
    RunRecord,
    RuntimeInfo,
    WeightsInfo,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_report_md_hoists_constant_fields_and_handles_empty_runs():
    with tempfile.TemporaryDirectory() as tmp:
        exp_dir = Path(tmp) / "exp_docs"
        exp_dir.mkdir()
        (exp_dir / "summary.md").write_text("# Notes\n", encoding="utf-8")

        spec = ExperimentSpec(
            exp_id="exp_docs",
            kind="baseline",
            model_key="gemini_ceiling",
            model_id="google/gemini",
            gpu="External API",
            benchmark_id="math",
        )
        bm = BenchmarkSpec(
            id="math",
            task_kind="selected",
            exec_pattern="repeat",
            scope="workflow",
            level="D6",
            modality="lm",
            mode="inference",
            stages=["load", "prefill", "decode"],
            primary_metric=PrimaryMetricSpec("score_pct", "higher_is_better"),
            quant_metrics=["score_pct", "completion_tokens", "peak_vram_gib"],
        )

        # 1. Empty runs -> no empty Results table; renders Included Records
        md_empty = render_experiment_report_md(exp_dir, spec=spec, runs=[], benchmark=bm)
        assert "## Results" not in md_empty
        assert "## Included Records" in md_empty
        assert "[`summary.md`](summary.md)" in md_empty

        # 2. Constant Weights/Runtime hoisted to Setup; empty VRAM/Quality omitted; RAM shown when measured
        r1 = RunRecord(
            run_id="r01_a",
            model_key="gemini_ceiling",
            gpu="External API",
            benchmark_id="math",
            runtime=RuntimeInfo(name="vllm", version="0.1"),
            status="ok",
            outcome="baseline",
            weights=WeightsInfo(checkpoint="m", quant="fp8", format="safetensors"),
            metrics={"score_pct": 85.0, "peak_ram_gib": 12.5, "completion_tokens": 1000},
            quality=QualityResult(verdict="unverified"),
        )
        r2 = RunRecord(
            run_id="r02_b",
            model_key="gemini_ceiling",
            gpu="External API",
            benchmark_id="math",
            runtime=RuntimeInfo(name="vllm", version="0.1"),
            status="ok",
            outcome="promoted",
            weights=WeightsInfo(checkpoint="m", quant="fp8", format="safetensors"),
            metrics={"score_pct": 90.0, "peak_ram_gib": 11.0, "completion_tokens": 900},
            quality=QualityResult(verdict="unverified"),
        )
        rp1 = exp_dir / "raw" / "r01_a" / "run.json"
        rp2 = exp_dir / "raw" / "r02_b" / "run.json"
        md_runs = render_experiment_report_md(exp_dir, spec=spec, runs=[(rp1, r1), (rp2, r2)], benchmark=bm)
        assert "| Weights | `fp8 / safetensors` |" in md_runs
        assert "| Runtime | `vllm` (0.1) |" in md_runs
        results_header = next(l for l in md_runs.splitlines() if l.startswith("| Run |"))
        assert "Weights" not in results_header
        assert "Runtime" not in results_header
        assert "Peak VRAM" not in results_header
        assert "Peak RAM (GiB)" in results_header
        assert "Quality" not in results_header
        assert "### Additional Metrics" in md_runs
        assert "`completion_tokens`" in md_runs


def test_common_bench_runner_dry_run_emits_valid_run_record():
    runner_path = REPO_ROOT / "bench_templates" / "common" / "scripts" / "bench_runner.py"
    spec = importlib.util.spec_from_file_location("bench_runner", runner_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(REPO_ROOT / "bench_templates", root / "bench_templates")
        out_path = mod.run_benchmark(
            repo_root=root,
            benchmark_id="t2i_default",
            exp_id="test_exp",
            run_id="r01_dry",
            model_key="demo_t2i",
            gpu="CPU Dry-Run",
            runtime_name="pytorch",
            checkpoint="demo/ckpt",
            quant="fp16",
            weights_format="safetensors",
            repeats=3,
            dry_run=True,
        )
        loaded = RunRecord.load(out_path)
        assert loaded.run_id == "r01_dry"
        assert loaded.metrics["first_ms"] > 0
        assert loaded.metrics["repeat_ms"] > 0
        assert loaded.metrics["s_per_img"] > 0
        assert set(loaded.stages.keys()) == {"load", "encode", "denoise", "decode"}
