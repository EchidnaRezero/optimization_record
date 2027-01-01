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
    TechniqueCatalog,
    TechniqueEntry,
    TechniqueImpl,
    WeightsInfo,
    check_experiment_drift,
)


def test_run_record_strict_validation():
    good = RunRecord(
        run_id="r01_base",
        model_key="krea2",
        gpu="NVIDIA L4 24GB",
        benchmark_id="t2i_default",
        runtime=RuntimeInfo(name="comfyui"),
        weights=WeightsInfo(checkpoint="Comfy-Org/Krea-2", quant="fp8_scaled", format="safetensors"),
        techniques=["ck_int8_attention"],
        applied_depths={"D2": ["ck_int8_attention"]},
        status="ok",
        outcome="baseline",
        metrics={"s_per_img": 100.0, "peak_vram_gib": 12.5},
        stages={"denoise": StageSample(ms=95000.0, peak_vram_gib=12.5, peak_ram_gib=18.2)},
        quality=QualityResult(verdict="pass", tags=[]),
        artifacts=[ArtifactRef(label="s1", kind="image", path="artifacts/s1.png")],
        note="Short single-line note",
    )
    with tempfile.TemporaryDirectory() as tmp:
        p = good.save(Path(tmp) / "run.json")
        loaded = RunRecord.load(p)
        assert loaded.run_id == "r01_base"
        assert loaded.weights is not None and loaded.weights.quant == "fp8_scaled"
        assert loaded.techniques == ["ck_int8_attention"]
        assert set(loaded.applied_depths.keys()) == {"D1", "D2", "D3", "D4", "D5", "D6"}

    # Long prose note is rejected (> 100 chars)
    with pytest.raises(ValueError, match="exceeds 100 chars"):
        RunRecord(
            run_id="r02",
            model_key="krea2",
            gpu="L4",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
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
            status="ok",
            outcome="rejected",
            note="line1\nline2",
        ).validate()

    # Unknown depth key is rejected
    with pytest.raises(ValueError, match="Unknown depths"):
        RunRecord(
            run_id="r04",
            model_key="krea2",
            gpu="L4",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            applied_depths={"D9": ["foo"]},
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
            status="ok",
            outcome="magic_win",
        ).validate()


def test_technique_benchmark_issue_roundtrip():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        cat = TechniqueCatalog(
            techniques=[
                TechniqueEntry(
                    id="custom_rust_attn",
                    depths=["D2", "D3"],
                    category="attention_kernel",
                    arch_levels=["L3"],
                    requires_sm=[89],
                    impls=[TechniqueImpl(runtime="custom_rust_cuda", apply="attn_v2", repo="local/attn")],
                )
            ],
        )
        tp = cat.save(root / "catalog.json")
        loaded_cat = TechniqueCatalog.load(tp)
        assert loaded_cat.techniques[0].id == "custom_rust_attn"
        assert loaded_cat.techniques[0].depths == ["D2", "D3"]

        bm = BenchmarkSpec(
            id="d2_attn_kernel",
            task_kind="selected",
            exec_pattern="single",
            scope="model",
            level="D2",
            modality="common",
            mode="inference",
            extends=None,
            script_ref="profile_attn.py",
            stages=["kernel"],
            primary_metric=PrimaryMetricSpec(key="ms", direction="lower_is_better"),
        )
        bp = bm.save(root / "benchmark.json")
        loaded_bm = BenchmarkSpec.load(bp)
        assert loaded_bm.stages == ["kernel"]
        assert loaded_bm.level == "D2"
        assert loaded_bm.modality == "common"
        assert loaded_bm.script_ref == "profile_attn.py"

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
            family="krea",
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
    assert "peak_ram_gib" in rec.stages["load"]
