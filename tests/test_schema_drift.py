"""Offline tests for strict schemas, StageRecorder, and unplanned-file drift detection."""

from __future__ import annotations

import tempfile
import time
from pathlib import Path

import pytest

from optimization_record import (
    ArtifactRef,
    BenchmarkSpec,
    ExperimentSpec,
    IssueRecord,
    PrimaryMetricSpec,
    QualityResult,
    RunRecord,
    RuntimeInfo,
    StageRecorder,
    StageSample,
    TechniqueEntry,
    TechniqueImpl,
    TechniqueLayerFile,
    check_experiment_drift,
)


def test_run_record_strict_validation():
    good = RunRecord(
        run_id="r01_base",
        model_key="krea2",
        gpu="NVIDIA L4 24GB",
        benchmark_id="t2i_default",
        runtime=RuntimeInfo(name="comfyui"),
        applied_layers={"L2": ["ck_int8_attention"]},
        status="ok",
        outcome="baseline",
        metrics={"s_per_img": 100.0, "peak_vram_gib": 12.5},
        stages={"denoise": StageSample(ms=95000.0, peak_vram_gib=12.5)},
        quality=QualityResult(verdict="pass", tags=[]),
        artifacts=[ArtifactRef(label="s1", kind="image", path="artifacts/s1.png")],
        note="Short single-line note",
    )
    with tempfile.TemporaryDirectory() as tmp:
        p = good.save(Path(tmp) / "run.json")
        loaded = RunRecord.load(p)
        assert loaded.run_id == "r01_base"
        assert set(loaded.applied_layers.keys()) == {"L1", "L2", "L3", "L4", "L5", "L6"}

    # Long prose note is rejected (> 100 chars)
    with pytest.raises(ValueError, match="exceeds 100 chars"):
        RunRecord(
            run_id="r02",
            model_key="krea2",
            gpu="L4",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            applied_layers={},
            status="ok",
            outcome="rejected",
            note="x" * 101,
        ).validate()

    # Multiline note is rejected
    with pytest.raises(ValueError, match="single line"):
        RunRecord(
            run_id="r03",
            model_key="krea2",
            gpu="L4",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            applied_layers={},
            status="ok",
            outcome="rejected",
            note="line1\nline2",
        ).validate()

    # Unknown layer key is rejected
    with pytest.raises(ValueError, match="Unknown layers"):
        RunRecord(
            run_id="r04",
            model_key="krea2",
            gpu="L4",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            applied_layers={"L9": ["foo"]},
            status="ok",
            outcome="rejected",
        ).validate()

    # Invalid outcome enum rejected
    with pytest.raises(ValueError, match="run.outcome"):
        RunRecord(
            run_id="r05",
            model_key="krea2",
            gpu="L4",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            applied_layers={},
            status="ok",
            outcome="magic_win",
        ).validate()


def test_technique_benchmark_issue_roundtrip():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        tlf = TechniqueLayerFile(
            layer="L2",
            techniques=[
                TechniqueEntry(
                    id="custom_rust_attn",
                    category="attention_kernel",
                    requires_sm=[89],
                    impls=[TechniqueImpl(runtime="custom_rust_cuda", apply="attn_v2", repo="local/attn")],
                )
            ],
        )
        tp = tlf.save(root / "L2.json")
        assert TechniqueLayerFile.load(tp).techniques[0].id == "custom_rust_attn"

        bm = BenchmarkSpec(
            id="t2i_default",
            task_kind="default",
            exec_pattern="single",
            scope="pipeline",
            stages=["load", "denoise", "decode"],
            primary_metric=PrimaryMetricSpec(key="s_per_img", direction="lower_is_better"),
        )
        bp = bm.save(root / "benchmark.json")
        assert BenchmarkSpec.load(bp).stages == ["load", "denoise", "decode"]

        iss = IssueRecord(
            exp_id="exp1",
            status="resolved",
            category="kernel_build",
            stage="load",
            symptom_tags=["sm89_missing"],
            cause="Missing SM89 build flag",
            resolution="Set TORCH_CUDA_ARCH_LIST=8.9",
            log_paths=["debug/err.log"],
        )
        ip = iss.save(root / "issue.json")
        assert IssueRecord.load(ip).status == "resolved"


def test_drift_detector_catches_unplanned_files():
    with tempfile.TemporaryDirectory() as tmp:
        exp_dir = Path(tmp) / "exp1"
        (exp_dir / "raw" / "r01").mkdir(parents=True)
        ExperimentSpec(
            exp_id="exp1",
            kind="baseline",
            model_key="krea2",
            model_id="Comfy-Org/Krea-2",
            gpu="L4",
            benchmark_id="t2i_default",
        ).save(exp_dir / "spec.json")
        (exp_dir / "raw" / "r01" / "run.json").write_text("{}", encoding="utf-8")
        (exp_dir / "report.md").write_text("# ok\n", encoding="utf-8")

        clean = check_experiment_drift(exp_dir)
        assert clean.passed
        assert clean.unplanned_files == []

        # Drop an unplanned debug script -> caught!
        (exp_dir / "tmp_debug.py").write_text("print(1)\n", encoding="utf-8")
        dirty = check_experiment_drift(exp_dir)
        assert not dirty.passed
        assert dirty.unplanned_files == ["tmp_debug.py"]


def test_stage_recorder():
    rec = StageRecorder(poll_interval_s=0.05)
    with rec.stage("load"):
        time.sleep(0.02)
    assert "load" in rec.stages
    assert rec.stages["load"]["ms"] >= 10.0
