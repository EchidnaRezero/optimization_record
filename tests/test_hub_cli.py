"""Offline end-to-end tests for optrec start, check, build, and query."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from optimization_record import (
    ArtifactRef,
    BenchmarkSpec,
    IssueRecord,
    PrimaryMetricSpec,
    QualCheckSpec,
    QualityResult,
    RunRecord,
    RuntimeInfo,
    StageSample,
    TechniqueCatalog,
    TechniqueEntry,
    TechniqueImpl,
    WeightsInfo,
    build_repository,
    query_benchmarks,
    query_catalog,
    query_techniques,
    start_experiment,
)
from optimization_record.cli import main as cli_main


def test_full_start_build_champion_promotion_and_issue_flow():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        TechniqueCatalog(
            techniques=[
                TechniqueEntry(
                    id="ck_attn",
                    depths=["D2", "D3"],
                    category="attention_kernel",
                    arch_levels=["L3"],
                    impls=[TechniqueImpl(runtime="comfyui", apply="--use-ck-attention")],
                )
            ],
        ).save(root / "techniques" / "catalog.json")

        BenchmarkSpec(
            id="t2i_default",
            task_kind="default",
            exec_pattern="single",
            scope="pipeline",
            level="D5",
            modality="image",
            mode="inference",
            stages=["load", "denoise", "decode"],
            primary_metric=PrimaryMetricSpec(key="s_per_img", direction="lower_is_better"),
            qual_check=QualCheckSpec(required=True, artifact_kind="image"),
        ).save(root / "bench_templates" / "image" / "t2i_default" / "benchmark.json")
        (root / "runtimes" / "comfyui").mkdir(parents=True)
        (root / "runtimes" / "comfyui" / "overview.md").write_text("# ComfyUI\n", encoding="utf-8")

        # 1. Start baseline experiment -> creates BOTH experiments/<id> and issues/<id>
        res1 = start_experiment(
            root,
            "20270101_krea2_base",
            model_key="krea2",
            model_id="Comfy-Org/Krea-2",
            family="krea",
            gpu="NVIDIA L4 24GB",
            benchmark_id="t2i_default",
            kind="baseline",
        )
        assert Path(res1["exp_dir"]).is_dir()
        assert Path(res1["issue_dir"]).is_dir()
        assert res1["champion_loaded"] == "no"

        exp1_raw = root / "experiments" / "20270101_krea2_base" / "raw" / "r01_base"
        (exp1_raw / "artifacts").mkdir(parents=True)
        (exp1_raw / "artifacts" / "out.png").write_bytes(b"PNG")
        RunRecord(
            run_id="r01_base",
            model_key="krea2",
            gpu="NVIDIA L4 24GB",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            weights=WeightsInfo(checkpoint="Comfy-Org/Krea-2", quant="fp8_scaled", format="safetensors"),
            techniques=[],
            status="ok",
            outcome="baseline",
            stages={"load": StageSample(ms=3000, peak_vram_gib=11.0), "denoise": StageSample(ms=150000, peak_vram_gib=13.4)},
            metrics={"s_per_img": 160.0, "peak_vram_gib": 13.4},
            quality=QualityResult(verdict="pass"),
            artifacts=[ArtifactRef(label="s1", kind="image", path="artifacts/out.png")],
            note="Initial baseline",
        ).save(exp1_raw / "run.json")

        # Build -> cleans empty issues/20270101_krea2_base, creates report.md + models/ hub
        b1 = build_repository(root)
        assert "20270101_krea2_base" in b1["empty_issues_cleaned"]
        assert not (root / "issues" / "20270101_krea2_base").exists()
        assert (root / "experiments" / "20270101_krea2_base" / "report.md").is_file()
        assert (root / "models" / "krea2" / "state.json").is_file()
        assert (root / "models" / "index.md").is_file()

        # 2. Start challenger experiment -> auto-loads current champion & family into spec.json!
        res2 = start_experiment(
            root,
            "20270102_krea2_ck",
            model_key="krea2",
            gpu="NVIDIA L4 24GB",
            benchmark_id="t2i_default",
            kind="challenger",
            target_primary=120.0,
        )
        assert res2["champion_loaded"] == "yes"
        spec2 = json.loads((root / "experiments" / "20270102_krea2_ck" / "spec.json").read_text(encoding="utf-8"))
        assert spec2["family"] == "krea"
        assert spec2["champion_ref"]["run_id"] == "r01_base"
        assert spec2["champion_ref"]["primary_value"] == 160.0

        # Add promoted run (with multi-depth technique projected automatically!) + avoid run + issue
        exp2_raw = root / "experiments" / "20270102_krea2_ck" / "raw"
        RunRecord(
            run_id="r01_ck_ok",
            model_key="krea2",
            gpu="NVIDIA L4 24GB",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            weights=WeightsInfo(checkpoint="Comfy-Org/Krea-2", quant="fp8_scaled", format="safetensors"),
            techniques=["ck_attn"],
            status="ok",
            outcome="promoted",
            metrics={"s_per_img": 65.0, "peak_vram_gib": 13.4},
            quality=QualityResult(verdict="pass"),
            note="New champion 2.46x",
        ).save(exp2_raw / "r01_ck_ok" / "run.json")
        RunRecord(
            run_id="r02_bad",
            model_key="krea2",
            gpu="NVIDIA L4 24GB",
            benchmark_id="t2i_default",
            runtime=RuntimeInfo(name="comfyui"),
            weights=WeightsInfo(checkpoint="Comfy-Org/Krea-2", quant="fp8_scaled", format="safetensors"),
            applied_depths={"D2": ["fp16_acc"]},
            status="ok",
            outcome="avoid",
            metrics={"s_per_img": 145.0, "peak_vram_gib": 13.4},
            quality=QualityResult(verdict="broken", tags=["grain"]),
            note="Broken grain output",
        ).save(exp2_raw / "r02_bad" / "run.json")

        IssueRecord(
            exp_id="20270102_krea2_ck",
            status="resolved",
            category="env_conflict",
            stage="load",
            symptom_tags=["cuda_mismatch"],
            cause="cu126 wheel installed instead of cu130",
            resolution="Reinstalled torch cu130 wheel",
        ).save(root / "issues" / "20270102_krea2_ck" / "issue.json")

        b2 = build_repository(root)
        assert "20270102_krea2_ck" in b2["issues_processed"]
        assert (root / "issues" / "20270102_krea2_ck" / "issue.md").is_file()
        report2 = (root / "experiments" / "20270102_krea2_ck" / "report.md").read_text(encoding="utf-8")
        assert "## Linked Issue" in report2
        assert "issue.md" in report2

        # Verify champion promoted, by_quant populated, and multi-depth projected
        state = json.loads((root / "models" / "krea2" / "state.json").read_text(encoding="utf-8"))
        assert state["family"] == "krea"
        slot = state["slots"][0]
        assert slot["champion"]["run_id"] == "r01_ck_ok"
        assert slot["by_quant"]["fp8_scaled"]["run_id"] == "r01_ck_ok"
        assert "ck_attn" in slot["champion"]["applied_depths"]["D2"]
        assert "ck_attn" in slot["champion"]["applied_depths"]["D3"]
        assert [h["run_id"] for h in slot["history"]] == ["r01_base", "r01_ck_ok"]
        assert len(slot["avoid"]) == 1
        assert len(state["issues"]) == 1

        # Verify query by depth, family, quant, technique, benchmarks, and runtime link
        hub_rows = query_catalog(root, family="krea", gpu="L4", depth="D3", quant="fp8_scaled", technique="ck_attn")
        assert len(hub_rows) == 1
        assert hub_rows[0]["champion_run_id"] == "r01_ck_ok"
        tech_rows = query_techniques(root, depth="D3", runtime="comfyui")
        assert len(tech_rows) == 1
        bench_rows = query_benchmarks(root, level="D5", modality="image")
        assert len(bench_rows) == 1 and bench_rows[0]["id"] == "t2i_default"
        summary_md = (root / "models" / "krea2" / "summary.md").read_text(encoding="utf-8")
        assert "../../runtimes/comfyui/overview.md" in summary_md
        assert (root / "techniques" / "index.md").is_file()
        assert (root / "runtimes" / "index.md").is_file()
        assert (root / "bench_templates" / "index.md").is_file()

        # CLI check passes on clean repo, fails on unplanned file
        assert cli_main(["check", "--root", str(root)]) == 0
        (root / "experiments" / "20270102_krea2_ck" / "stray.log").write_text("oops", encoding="utf-8")
        assert cli_main(["check", "--root", str(root)]) == 2


def test_real_repo_check_and_build():
    repo_root = Path(__file__).resolve().parents[1]
    assert cli_main(["build", "--root", str(repo_root)]) == 0
    assert cli_main(["check", "--root", str(repo_root)]) == 0
    rows = query_catalog(repo_root)
    assert len(rows) >= 4
