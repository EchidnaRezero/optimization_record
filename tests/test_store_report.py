"""Offline tests for the SQLite store, report config generator, and CLI."""

from __future__ import annotations

import json
import os
import tempfile
from dataclasses import replace
from pathlib import Path

import pytest

from optimization_record import (
    ArtifactRef,
    EngineInfo,
    RunRecord,
    StageTiming,
    TechniqueEntry,
    export_catalog_json,
    query_runs,
    sync_runs,
)
from optimization_record.cli import main as cli_main
from optimization_record.report import _format_throughput, build_unit_a_config


@pytest.fixture
def tmp_dir():
    with tempfile.TemporaryDirectory() as directory:
        yield Path(directory)


def test_sync_query_export_multidomain(tmp_dir):
    root = tmp_dir / "experiments"
    db = tmp_dir / "index" / "runs.sqlite"
    slm_run = RunRecord(
        model_id="Qwen3.5-9B",
        engine=EngineInfo("vllm", "0.8.0", "abc1234"),
        gpu="L4",
        latency_ms=120.0,
        architecture_family="slm",
        mode="inference",
        backend_type="http_server",
        record_level="verified_run",
        run_id="l4_fp8",
        options={"prompt": "private"},
        batch_size=2,
        cold_start_ms=20.0,
        output_tokens=10,
        reasoning_tokens=8,
        finish_reason="length",
        peak_gpu_memory_mib=14200.0,
    )
    dit_run = RunRecord(
        model_id="FLUX-dev",
        engine=EngineInfo("comfyui", "0.3.0", "def5678"),
        gpu="L4",
        latency_ms=8500.0,
        architecture_family="dit",
        mode="inference",
        backend_type="comfyui",
        record_level="analyzed",
        run_id="l4_gguf_spectrum",
        techniques=[
            TechniqueEntry("quantization", "gguf_q4_k_m"),
            TechniqueEntry("caching_or_skip", "spectrum", {"node": "SpectrumKSampler"}),
        ],
        metrics={"steps_per_s": 2.4},
        artifacts=[ArtifactRef("image", "prompt_01", "artifacts/prompt_01.webp")],
        peak_gpu_memory_mib=16800.0,
    )
    train_run = RunRecord(
        model_id="VLA-7B",
        engine=EngineInfo("pytorch", "2.7.0"),
        gpu="A100-40GB",
        latency_ms=400.0,
        architecture_family="vla",
        mode="train",
        backend_type="cli_runner",
        record_level="verified_run",
        run_id="a100_qlora",
        metrics={"samples_per_sec": 12.5},
        peak_gpu_memory_mib=32100.0,
    )

    source = slm_run.save(root / "exp1" / "raw" / "l4_fp8" / "run_record.json")
    dit_run.save(root / "exp2" / "raw" / "l4_gguf_spectrum" / "run_record.json")
    train_run.save(root / "exp3" / "raw" / "a100_qlora" / "run_record.json")
    (root / "ignored.json").write_text("invalid", encoding="utf-8")

    assert sync_runs(db, root) == 3
    assert len(query_runs(db, architecture_family="dit")) == 1
    assert len(query_runs(db, mode="train")) == 1
    assert len(query_runs(db, gpu="L4")) == 2
    assert query_runs(db, model_id="' OR 1=1 --") == []

    replace(slm_run, latency_ms=80.0).save(source)
    sync_runs(db, root)
    updated, = query_runs(db, model_id="Qwen3.5-9B", gpu="L4")
    assert updated["inference_ms"] == 60.0

    out = tmp_dir / "static" / "catalog.json"
    export_catalog_json(db, out)
    payload = out.read_text(encoding="utf-8")
    catalog = json.loads(payload)["runs"]
    assert len(catalog) == 3
    assert "source_path" not in payload and "private" not in payload


def test_ordering_and_validation_rollback(tmp_dir):
    db = tmp_dir / "runs.db"
    sync_runs(db, tmp_dir)
    assert query_runs(db) == []
    for name, latency, timestamp in [
        ("slow", 120.0, 100),
        ("fast", 50.0, 100),
        ("new", 500.0, 200),
        ("zero", 0.0, 100),
    ]:
        run = RunRecord(name, EngineInfo("test"), "G4", latency, output_tokens=10)
        path = run.save(tmp_dir / name / "run_record.json")
        os.utime(path, (timestamp, timestamp))
    sync_runs(db, tmp_dir)
    rows = query_runs(db)
    assert [r["model_id"] for r in rows] == ["new", "fast", "slow", "zero"]

    run.output_tokens = -1
    run.save(tmp_dir / "invalid" / "run_record.json")
    with pytest.raises(ValueError, match="token count"):
        sync_runs(db, tmp_dir)
    assert query_runs(db) == rows


def test_unit_a_report_config_and_cli(tmp_dir):
    exp_dir = tmp_dir / "flux_l4_2026-12"
    r1 = RunRecord(
        model_id="FLUX-dev",
        engine=EngineInfo("comfyui", "0.3.0"),
        gpu="L4",
        latency_ms=10000.0,
        architecture_family="dit",
        backend_type="comfyui",
        run_id="r01_base",
        metrics={"steps_per_s": 2.0},
        peak_gpu_memory_mib=18500.0,
    )
    r2 = replace(
        r1,
        run_id="r02_spectrum",
        latency_ms=6200.0,
        metrics={"steps_per_s": 3.2},
        artifacts=[ArtifactRef("image", "prompt_01", "artifacts/prompt_01.webp")],
    )
    r1.save(exp_dir / "raw" / "r01_base" / "run_record.json")
    r2.save(exp_dir / "raw" / "r02_spectrum" / "run_record.json")

    cfg = build_unit_a_config(exp_dir, date_str="2026-12-23")
    assert cfg["template"] == "unit-a"
    assert cfg["setups"][0]["variableRole"] == "조작 대상"
    assert cfg["setups"][0]["variableItems"] == ["r01_base", "r02_spectrum"]
    assert [r["targetRef"] for r in cfg["results"][0]["table"]["rows"]] == ["r01_base", "r02_spectrum"]
    assert [c["metricRef"] for c in cfg["results"][0]["table"]["columns"]] == [
        m["name"] for m in cfg["metrics"]
    ]

    assert cli_main(["validate", str(exp_dir)]) == 0
    assert cli_main(["report", str(exp_dir), "--config-only", "--date", "2026-12-23"]) == 0
    assert (exp_dir / "report_config.json").is_file()


def test_models_table_and_index_generation(tmp_dir):
    models_root = tmp_dir / "models"
    (models_root / "flux_dev").mkdir(parents=True)
    (models_root / "flux_dev" / "meta.json").write_text(
        json.dumps(
            {
                "model_id": "FLUX-dev",
                "display_name": "FLUX.1-dev",
                "primary_family": "dit",
                "tags": ["dit", "t2i"],
                "modes": ["inference"],
                "status": "analyzed",
                "summary": "L4 24GB verified",
            }
        ),
        encoding="utf-8",
    )
    runs_root = tmp_dir / "experiments"
    RunRecord("FLUX-dev", EngineInfo("comfyui"), "L4", 5000.0, architecture_family="dit").save(
        runs_root / "e1" / "raw" / "r1" / "run_record.json"
    )
    db = tmp_dir / "runs.sqlite"
    idx = models_root / "index.md"
    assert (
        cli_main(
            [
                "sync",
                "--runs-root",
                str(runs_root),
                "--models-root",
                str(models_root),
                "--db",
                str(db),
                "--index-out",
                str(idx),
            ]
        )
        == 0
    )
    text = idx.read_text(encoding="utf-8")
    assert "## DIT" in text
    assert "`flux_dev`" in text
    assert "L4 (1)" in text
    assert cli_main(["query", "--target", "models", "--arch", "dit", "--db", str(db)]) == 0


def test_query_runs_execution_scope_and_cli_scope(tmp_dir, capsys):
    root = tmp_dir / "experiments"
    db = tmp_dir / "runs.sqlite"
    standalone_run = RunRecord(
        model_id="whisper-large-v3",
        engine=EngineInfo("pytorch", "2.7.0"),
        gpu="L4",
        latency_ms=400.0,
        run_id="r01_standalone",
    )
    pipeline_run = RunRecord(
        model_id="voice-pipeline",
        engine=EngineInfo("pytorch", "2.7.0"),
        gpu="L4",
        latency_ms=1200.0,
        execution_scope="pipeline",
        run_id="r02_pipeline",
        stages=[StageTiming("stt", "whisper", 350.0), StageTiming("tts", "kokoro", 250.0)],
        artifacts=[ArtifactRef("audio", "out_01", "artifacts/out_01.wav")],
    )
    standalone_run.save(root / "e1" / "raw" / "r01_standalone" / "run_record.json")
    pipeline_run.save(root / "e1" / "raw" / "r02_pipeline" / "run_record.json")

    assert sync_runs(db, root) == 2
    pipe_rows = query_runs(db, execution_scope="pipeline")
    assert [r["run_id"] for r in pipe_rows] == ["r02_pipeline"]
    assert pipe_rows[0]["execution_scope"] == "pipeline"

    stand_rows = query_runs(db, execution_scope="standalone")
    assert [r["run_id"] for r in stand_rows] == ["r01_standalone"]

    capsys.readouterr()
    assert cli_main(["query", "--db", str(db), "--scope", "pipeline"]) == 0
    cli_rows = json.loads(capsys.readouterr().out)
    assert [r["run_id"] for r in cli_rows] == ["r02_pipeline"]


def test_format_throughput_rtf_and_e2e_s():
    base = RunRecord(
        model_id="kokoro-tts",
        engine=EngineInfo("pytorch", "2.7.0"),
        gpu="L4",
        latency_ms=500.0,
    )
    assert _format_throughput(replace(base, metrics={"rtf": 0.18})) == "0.18 RTF"
    assert _format_throughput(replace(base, metrics={"e2e_s": 1.42})) == "1.42 s"
    assert _format_throughput(replace(base, status="error", metrics={"rtf": 0.18})) == "—"
