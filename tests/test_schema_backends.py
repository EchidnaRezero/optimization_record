"""Offline tests for specs, schema, probes, and backend plan builders."""

from __future__ import annotations

import json
import tempfile
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

import pytest

from optimization_record import (
    ArtifactRef,
    EngineInfo,
    HardwareProbe,
    ModelSpec,
    RunRecord,
    StageTiming,
    TechniqueEntry,
    diagnose_bottlenecks,
    engine_info,
    load_model_spec,
)
from optimization_record.backends import cli_runner, comfyui, vllm

SPEC = load_model_spec("Qwen/Qwen4-35B-A3B-FP8")


def test_model_spec_registry():
    assert isinstance(SPEC, ModelSpec)
    assert SPEC.model_id == "Qwen/Qwen4-35B-A3B-FP8"
    assert load_model_spec("Qwen4-35B-A3B-FP8") == SPEC
    assert SPEC.cpu_offload == ("ngram_embedding",)
    assert SPEC.version_requirements
    qwen35 = load_model_spec("Qwen/Qwen3.5-9B")
    assert qwen35.model_id == "Qwen/Qwen3.5-9B"
    assert load_model_spec("Qwen3.5-9B") == qwen35
    assert not qwen35.trust_remote_code
    with pytest.raises(KeyError):
        load_model_spec("unknown")


@pytest.mark.parametrize(
    "gpu,dtype",
    [
        ("NVIDIA RTX PRO 6000 Blackwell", "nvfp4"),
        ("RTX_PRO_6000", "nvfp4"),
        ("G4", "nvfp4"),
        ("B200", "nvfp4"),
        ("H100 SXM", "fp8"),
        ("A100 80GB", "auto"),
        ("L4", "auto"),
    ],
)
def test_vllm_serve_plan(gpu, dtype):
    engine = EngineInfo("vllm", "test", "abcd")
    plan = vllm.build_serve_plan(SPEC, gpu, engine=engine)
    assert plan.backend_type == "http_server"
    assert plan.engine == engine
    assert plan.env["FLASHINFER_WORKSPACE_BASE"] == "/workspace/.cache/flashinfer"
    assert plan.env["TRITON_CACHE_DIR"] == "/workspace/.cache/triton"
    cmd = plan.argv
    assert cmd[:3] == ["vllm", "serve", SPEC.model_id]
    assert "--trust-remote-code" in cmd
    assert cmd[cmd.index("--max-num-seqs") + 1] == plan.env["MAX_NUM_SEQS"] == "8"
    assert cmd[cmd.index("--reasoning-parser") + 1] == "qwen4"
    assert cmd[cmd.index("--generation-config") + 1] == "auto"
    if dtype == "auto":
        assert "--kv-cache-dtype" not in cmd
        assert "--attention-config.indexer_kv_dtype" not in cmd
    else:
        assert cmd[cmd.index("--kv-cache-dtype") + 1] == dtype
        assert cmd[cmd.index("--attention-config.indexer_kv_dtype") + 1] == "fp8"


def test_provenance_and_other_backends():
    with patch("optimization_record.schema._version", return_value="0.36.0rc1.dev154+gd85892a64"):
        assert engine_info("vllm").commit == "d85892a64"
    with pytest.raises(ValueError):
        vllm.build_serve_plan(SPEC, "A100", max_num_seqs=0)

    train_plan = cli_runner.build_cli_plan(
        ["torchrun", "--nproc_per_node=1", "train.py"],
        "A100-40GB",
        engine_name="pytorch",
        mode="train",
    )
    assert train_plan.backend_type == "cli_runner"
    assert train_plan.mode == "train"

    wf = {"1": {"class_type": "KSampler", "inputs": {"steps": 20}}}
    c_plan = comfyui.build_comfyui_plan(
        wf,
        "L4",
        custom_nodes=[{"repo": "https://example.com/spectrum", "commit": "1234abc"}],
    )
    assert c_plan.backend_type == "comfyui"
    assert len(c_plan.payload["workflow_sha256"]) == 64
    assert c_plan.payload["custom_nodes"][0]["commit"] == "1234abc"

    with pytest.raises(ValueError, match="API format"):
        comfyui.build_comfyui_plan({"nodes": [{"id": 1, "type": "KSampler"}], "links": []}, "L4")
    with pytest.raises(ValueError, match="API format"):
        comfyui.build_comfyui_plan({"definitions": {"subgraphs": []}}, "L4")


def test_run_record_roundtrip_and_diagnose():
    engine = EngineInfo("vllm", "test", "abcd", "2.7", "12.8", "3.2")
    plan = vllm.build_serve_plan(SPEC, "H100", engine=engine)
    run = RunRecord(
        model_id=SPEC.model_id,
        engine=plan.engine,
        gpu=plan.gpu,
        latency_ms=2000.0,
        architecture_family="slm",
        mode="inference",
        backend_type="http_server",
        record_level="analyzed",
        run_id="r01_fp8",
        baseline_run_id="r00_base",
        techniques=[
            TechniqueEntry("quantization", "fp8_kv", {"engine": "vllm"}, {"kv_cache_dtype": "fp8"})
        ],
        options={"argv": plan.argv, "env": plan.env},
        metrics={"tok_per_s": 200.0},
        quality={"pass_rate": 0.98},
        artifacts=[ArtifactRef("heatmap", "layer_sim", "artifacts/layer_sim.png", "analysis")],
        cold_start_ms=1500.0,
        input_tokens=10,
        output_tokens=100,
        reasoning_tokens=90,
        peak_gpu_memory_mib=4096.0,
        peak_cpu_memory_mib=1024.0,
        gpu_utilization_pct=20.0,
        finish_reason="length",
    )
    with tempfile.TemporaryDirectory() as tmp:
        restored = RunRecord.load(run.save(Path(tmp) / "runs" / "run_record.json"))
    assert restored == run
    assert restored.inference_ms == 500.0
    assert set(diagnose_bottlenecks(restored)) == {
        "batch_one_idle",
        "high_reasoning_ratio",
        "length_truncation",
        "cold_start",
    }
    warm = replace(run, cold_start_ms=0.0, finish_reason="stop", reasoning_tokens=10)
    assert diagnose_bottlenecks(replace(warm, batch_size=8)) == []
    assert diagnose_bottlenecks(replace(warm, gpu_utilization_pct=95.0)) == []
    assert diagnose_bottlenecks(replace(warm, gpu_utilization_pct=None)) == ["batch_one_idle_risk"]
    assert "oom" in diagnose_bottlenecks(replace(warm, status="oom"))

    with pytest.raises(ValueError):
        replace(run, reasoning_tokens=101)
    with pytest.raises(ValueError):
        replace(run, cold_start_ms=2001.0)
    with pytest.raises(ValueError):
        ArtifactRef("image", "p1", "/abs/path.png")


def test_hardware_probe_offline():
    with HardwareProbe(poll_interval_s=0.05) as probe:
        _ = sum(range(1000))
    assert probe.summary is not None
    assert probe.summary.wall_time_ms >= 0.0


def test_pipeline_stage_timing_audio_artifact_and_overhead():
    stages = [
        StageTiming(name="stt", component="whisper-large-v3", elapsed_ms=320.125, peak_gpu_memory_mib=3200.0),
        StageTiming(name="llm", component="qwen3-8b", elapsed_ms=410.25, notes="streamed"),
        StageTiming(name="tts", component="kokoro", elapsed_ms=150.0),
    ]
    run = RunRecord(
        model_id="voice-assistant-pipeline",
        engine=EngineInfo("pytorch", "2.7.0"),
        gpu="L4",
        latency_ms=1100.5,
        cold_start_ms=100.0,
        execution_scope="pipeline",
        artifacts=[ArtifactRef("audio", "reply_01", "artifacts/reply_01.wav")],
        stages=stages,
    )
    assert run.platform_overhead_ms == 120.125

    with tempfile.TemporaryDirectory() as tmp:
        restored = RunRecord.load(run.save(Path(tmp) / "run_record.json"))
    assert restored == run
    assert restored.execution_scope == "pipeline"
    assert restored.stages == stages
    assert restored.platform_overhead_ms == 120.125

    standalone = replace(run, execution_scope="standalone", stages=[])
    assert standalone.platform_overhead_ms is None

    over_budget = replace(run, latency_ms=500.0, cold_start_ms=0.0)
    assert over_budget.platform_overhead_ms == 0.0

    with pytest.raises(ValueError, match="execution_scope"):
        replace(run, execution_scope="distributed")
    with pytest.raises(ValueError, match="Stage name"):
        StageTiming(name="   ", elapsed_ms=10.0)
    with pytest.raises(ValueError, match="elapsed_ms"):
        StageTiming(name="tts", elapsed_ms=-1.0)


def test_existing_experiment_run_records_load_backward_compatible():
    legacy_payload = {
        "model_id": "Comfy-Org/MOSS-Image",
        "engine": {"name": "comfyui", "version": "0.3.0"},
        "gpu": "NVIDIA L4 24GB",
        "latency_ms": 28500.0,
        "architecture_family": "dit",
        "mode": "inference",
        "backend_type": "comfyui",
        "record_level": "verified_run",
        "status": "ok",
        "run_id": "r01_legacy",
        "techniques": [],
        "options": {},
        "metrics": {"seconds_per_image": 28.5},
        "quality": {},
        "artifacts": [],
        "batch_size": 1,
        "input_tokens": 0,
        "output_tokens": 0,
        "peak_gpu_memory_mib": 6000.64,
        "cold_start_ms": 0.0,
    }
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "run_record.json"
        path.write_text(json.dumps(legacy_payload), encoding="utf-8")
        loaded = RunRecord.load(path)
    assert loaded.execution_scope == "standalone"
    assert loaded.stages == []
    assert loaded.platform_overhead_ms is None


def test_run_record_load_strips_derived_keys_and_supports_blocked_status():
    run = RunRecord(
        model_id="Qwen/Qwen4-35B-A3B-FP8",
        engine=EngineInfo("vllm", "0.36.0"),
        gpu="L4",
        latency_ms=0.0,
        status="blocked",
        error_message="Requires >24GB VRAM",
    )
    with tempfile.TemporaryDirectory() as tmp:
        path = run.save(Path(tmp) / "run_record.json")
        raw = json.loads(path.read_text(encoding="utf-8"))
        raw["active_ms"] = 0.0
        raw["inference_ms"] = 0.0
        raw["platform_overhead_ms"] = None
        path.write_text(json.dumps(raw), encoding="utf-8")
        loaded = RunRecord.load(path)
    assert loaded == run
    assert loaded.status == "blocked"


def test_diagnose_bottlenecks_dit_ignores_missing_gpu_util():
    dit_run = RunRecord(
        model_id="Comfy-Org/MOSS-Image",
        engine=EngineInfo("comfyui"),
        gpu="L4",
        latency_ms=28500.0,
        architecture_family="dit",
        backend_type="comfyui",
        batch_size=1,
        gpu_utilization_pct=None,
    )
    assert "batch_one_idle_risk" not in diagnose_bottlenecks(dit_run)
    assert "batch_one_idle" in diagnose_bottlenecks(replace(dit_run, gpu_utilization_pct=20.0))
    slm_run = replace(dit_run, architecture_family="slm", backend_type="http_server")
    assert "batch_one_idle_risk" in diagnose_bottlenecks(slm_run)
