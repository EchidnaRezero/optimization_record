"""Offline tests for the SQLite store, report config generator, and CLI."""

from __future__ import annotations

import json
import os
import sqlite3
import tempfile
from contextlib import closing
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
from optimization_record.cli import build_parser, main as cli_main
from optimization_record.report import _format_throughput, build_unit_a_config, render_report_html
from optimization_record.store import query_models, sync_models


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
    assert _format_throughput(replace(base, metrics={"s_per_step": 0.45})) == "0.45 s/step"
    assert _format_throughput(replace(base, metrics={"s_per_fwd": 2.104})) == "2.104 s/fwd"
    assert _format_throughput(replace(base, metrics={"tokens_per_sec": 128.5})) == "128.5 tok/s"
    assert _format_throughput(replace(base, metrics={"conc8_tok_per_s": 559.2})) == "559.2 tok/s (c8)"
    assert _format_throughput(replace(base, metrics={"conc16_tok_per_s": 820.0})) == "820.0 tok/s (c16)"
    assert (
        _format_throughput(replace(base, metrics={"tok_per_s": 155.9, "conc8_tok_per_s": 559.2}))
        == "155.9 / 559.2 tok/s (c8)"
    )
    assert (
        _format_throughput(
            replace(
                base,
                batch_size=4,
                metrics={"tok_per_s": 100.0, "conc4_tok_per_s": 320.0, "conc8_tok_per_s": 550.0},
            )
        )
        == "100.0 / 320.0 tok/s (c4)"
    )
    assert _format_throughput(replace(base, status="error", metrics={"rtf": 0.18})) == "—"


def test_store_model_aliases_stale_pruning_and_column_migration(tmp_dir):
    models_root = tmp_dir / "models"
    (models_root / "qwen4_35b_a3b").mkdir(parents=True)
    (models_root / "qwen4_35b_a3b" / "meta.json").write_text(
        json.dumps(
            {
                "model_id": "Qwen/Qwen4-35B-A3B-FP8",
                "model_id_aliases": ["Qwen/Qwen4-35B-A3B"],
                "display_name": "Qwen4-35B-A3B",
                "primary_family": "slm",
                "tags": ["slm", "moe"],
                "modes": ["inference"],
                "status": "analyzed",
                "summary": "FP8 + BF16",
            }
        ),
        encoding="utf-8",
    )

    runs_root = tmp_dir / "experiments"
    fp8_path = RunRecord(
        model_id="Qwen/Qwen4-35B-A3B-FP8",
        engine=EngineInfo("vllm", "0.36.0"),
        gpu="G4",
        latency_ms=1000.0,
        input_tokens=120,
        output_tokens=240,
        execution_scope="pipeline",
        stages=[StageTiming("prefill", "vllm", 200.0), StageTiming("decode", "vllm", 700.0)],
        run_id="r01_fp8",
    ).save(runs_root / "exp1" / "raw" / "r01_fp8" / "run_record.json")
    bf16_path = RunRecord(
        model_id="Qwen/Qwen4-35B-A3B",
        engine=EngineInfo("vllm", "0.36.0"),
        gpu="H100",
        latency_ms=1200.0,
        record_level="analyzed",
        status="ok",
        run_id="r02_bf16",
    ).save(runs_root / "exp1" / "raw" / "r02_bf16" / "run_record.json")
    err_path = RunRecord(
        model_id="Qwen/Qwen4-35B-A3B",
        engine=EngineInfo("vllm", "0.36.0"),
        gpu="A100",
        latency_ms=500.0,
        status="error",
        error_message="boom",
        run_id="r03_err",
    ).save(runs_root / "exp1" / "raw" / "r03_err" / "run_record.json")
    unref_path = RunRecord(
        model_id="Qwen/Qwen4-35B-A3B-FP8",
        engine=EngineInfo("vllm", "0.36.0"),
        gpu="L4",
        latency_ms=900.0,
        record_level="unverified_ref",
        status="ok",
        run_id="r04_unref",
    ).save(runs_root / "exp1" / "raw" / "r04_unref" / "run_record.json")

    db = tmp_dir / "runs.sqlite"
    # Pre-create legacy runs table missing new columns to verify ALTER TABLE migration
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute(
            """
            CREATE TABLE runs (
                source_path TEXT PRIMARY KEY,
                source_mtime_ns INTEGER NOT NULL,
                run_id TEXT,
                baseline_run_id TEXT,
                model_id TEXT NOT NULL,
                architecture_family TEXT NOT NULL,
                mode TEXT NOT NULL,
                backend_type TEXT NOT NULL,
                record_level TEXT NOT NULL,
                status TEXT NOT NULL,
                engine_name TEXT NOT NULL,
                engine_version TEXT,
                engine_commit TEXT,
                gpu TEXT NOT NULL,
                batch_size INTEGER NOT NULL,
                latency_ms REAL NOT NULL,
                cold_start_ms REAL NOT NULL,
                inference_ms REAL NOT NULL,
                output_tokens INTEGER NOT NULL,
                reasoning_tokens INTEGER,
                finish_reason TEXT,
                peak_gpu_memory_mib REAL,
                peak_cpu_memory_mib REAL,
                gpu_utilization_pct REAL,
                bottlenecks_json TEXT NOT NULL,
                techniques_json TEXT NOT NULL,
                metrics_json TEXT NOT NULL,
                quality_json TEXT NOT NULL,
                artifacts_json TEXT NOT NULL,
                options_json TEXT NOT NULL
            )
            """
        )

    assert sync_runs(db, runs_root) == 4
    assert sync_models(db, models_root) == 1

    models = query_models(db)
    assert len(models) == 1
    assert models[0]["run_count"] == 2
    assert models[0]["gpus"] == ["G4", "H100"]
    assert models[0]["verified_gpus"] == ["G4", "H100"]

    catalog_path = tmp_dir / "catalog.json"
    export_catalog_json(db, catalog_path)
    exported = json.loads(catalog_path.read_text(encoding="utf-8"))["runs"]
    by_id = {r["run_id"]: r for r in exported}
    assert by_id["r01_fp8"]["input_tokens"] == 120
    assert by_id["r01_fp8"]["platform_overhead_ms"] == 100.0
    assert len(by_id["r01_fp8"]["stages"]) == 2
    assert by_id["r03_err"]["error_message"] == "boom"

    # Delete runs and verify sync_runs prunes stale rows
    bf16_path.unlink()
    err_path.unlink()
    unref_path.unlink()
    assert fp8_path.is_file()
    assert sync_runs(db, runs_root) == 1
    remaining = query_runs(db)
    assert [r["run_id"] for r in remaining] == ["r01_fp8"]


def test_cli_runs_db_path_default(monkeypatch):
    monkeypatch.setenv("RUNS_DB_PATH", "custom/runs.sqlite")
    parser = build_parser()
    assert parser.parse_args(["sync"]).db == "custom/runs.sqlite"
    assert parser.parse_args(["query"]).db == "custom/runs.sqlite"

    monkeypatch.setattr("optimization_record.cli.resolve_setting", lambda _name: None)
    fallback_parser = build_parser()
    assert fallback_parser.parse_args(["sync"]).db == "local/runs.sqlite"
    assert fallback_parser.parse_args(["query"]).db == "local/runs.sqlite"


def test_report_record_level_limits_and_html_title(tmp_dir, monkeypatch):
    exp_dir = tmp_dir / "exp_unref"
    RunRecord(
        model_id="Qwen/Qwen3.5-9B",
        engine=EngineInfo("vllm", "0.8.0"),
        gpu="L4",
        latency_ms=1000.0,
        record_level="unverified_ref",
        run_id="r01_ref",
    ).save(exp_dir / "raw" / "r01_ref" / "run_record.json")

    cfg = build_unit_a_config(exp_dir, title="Custom <Title> & Report", date_str="2026-12-24")
    limits_text = " ".join(cfg["limits"][0]["items"])
    assert "unverified_ref" in limits_text
    assert "단발 실측(verified_run)" not in limits_text

    tpl_dir = tmp_dir / "design_template"
    (tpl_dir / "scripts").mkdir(parents=True)
    (tpl_dir / "scripts" / "export-html.mjs").write_text("// stub\n", encoding="utf-8")

    def fake_run(cmd, cwd=None, check=False):
        out_html = Path(cmd[3])
        out_html.write_text(
            "<!doctype html><html><head><title>Showcase Design Template</title></head><body>ok</body></html>",
            encoding="utf-8",
        )

    monkeypatch.setattr("optimization_record.report.subprocess.run", fake_run)
    _, html_path = render_report_html(
        exp_dir,
        design_template_dir=tpl_dir,
        title="Custom <Title> & Report",
        date_str="2026-12-24",
    )
    assert html_path is not None
    html_text = html_path.read_text(encoding="utf-8")
    assert "<title>Custom &lt;Title&gt; &amp; Report</title>" in html_text
    assert "Showcase Design Template" not in html_text


def test_report_quality_degraded_status_tagging(tmp_dir):
    exp_dir = tmp_dir / "exp_quality"
    base = RunRecord(
        model_id="Comfy-Org/Krea-2",
        engine=EngineInfo("comfyui", "0.3.0"),
        gpu="L4",
        latency_ms=10000.0,
        architecture_family="dit",
        backend_type="comfyui",
        record_level="analyzed",
        run_id="r01_clean",
    )
    base.save(exp_dir / "raw" / "r01_clean" / "run_record.json")
    replace(base, run_id="r02_combo_degraded").save(
        exp_dir / "raw" / "r02_combo_degraded" / "run_record.json"
    )
    replace(base, run_id="r03_flag", metrics={"quality_degraded": True}).save(
        exp_dir / "raw" / "r03_flag" / "run_record.json"
    )
    replace(base, run_id="r04_visual_fail", metrics={"visual_check": "fail"}).save(
        exp_dir / "raw" / "r04_visual_fail" / "run_record.json"
    )

    cfg = build_unit_a_config(exp_dir, date_str="2026-12-24")
    rows_by_label = {r["label"]: r["cells"][-1] for r in cfg["results"][0]["table"]["rows"]}
    assert rows_by_label["r01_clean"] == {"value": "ok (analyzed)", "tone": "ok"}
    for label in ("r02_combo_degraded", "r03_flag", "r04_visual_fail"):
        assert rows_by_label[label] == {"value": "ok (analyzed · quality degraded)", "tone": "warn"}
