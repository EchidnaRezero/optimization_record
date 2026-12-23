"""Offline tests for init-model, add-issue, init-exp, and check-repo CLI commands."""

from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

import pytest

from optimization_record import EngineInfo, RunRecord
from optimization_record.cli import main as cli_main
from optimization_record.scaffold import add_issue, check_repo, init_experiment, init_model


def test_init_model_and_add_issue():
    with tempfile.TemporaryDirectory() as tmp:
        models_root = Path(tmp) / "models"
        assert (
            cli_main(
                [
                    "init-model",
                    "flux_dev",
                    "--model-id",
                    "black-forest-labs/FLUX.1-dev",
                    "--arch",
                    "dit",
                    "--tags",
                    "dit,t2i",
                    "--models-root",
                    str(models_root),
                ]
            )
            == 0
        )
        mdir = models_root / "flux_dev"
        assert (mdir / "recipes").is_dir()
        for fname in ("meta.json", "overview.md", "model_info.md", "issues.md"):
            assert (mdir / fname).is_file()

        assert (
            cli_main(
                [
                    "add-issue",
                    "flux_dev",
                    "--category",
                    "security",
                    "--title",
                    "Suspicious pickle checkpoint",
                    "--symptom",
                    "Repo contains .pkl weight file",
                    "--cause",
                    "Unverified community upload",
                    "--fix",
                    "Use official safetensors repo pinned by commit SHA",
                    "--date",
                    "2026-12-24",
                    "--models-root",
                    str(models_root),
                ]
            )
            == 0
        )
        text = (mdir / "issues.md").read_text(encoding="utf-8")
        assert "## [security] Suspicious pickle checkpoint (2026-12-24, resolved)" in text

        with pytest.raises(ValueError, match="Invalid category"):
            add_issue(
                "flux_dev",
                category="math_score",
                title="bad",
                symptom="bad",
                cause="bad",
                fix="bad",
                models_root=models_root,
            )


def test_init_experiment_and_check_repo():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["git", "init", "-q"], cwd=str(root), check=True)
        init_model("demo_m", model_id="org/demo", models_root=root / "models")
        exp = init_experiment(
            "demo__l4__2026-12",
            model_id="org/demo",
            gpu="L4",
            max_rounds=2,
            experiments_root=root / "experiments",
            date_str="2026-12-24",
        )
        assert (exp / "design.md").is_file()
        state = json.loads((exp / "loop_state.json").read_text(encoding="utf-8"))
        assert state["approved"] is False and state["max_rounds"] == 2
        RunRecord("org/demo", EngineInfo("vllm"), "L4", 100.0).save(
            exp / "raw" / "r01" / "run_record.json"
        )
        subprocess.run(["git", "add", "-A"], cwd=str(root), check=True)

        ok = check_repo(root)
        assert ok["passed"] is True
        assert ok["runs_checked"] == 1
        assert ok["models_checked"] == 1

        (root / "models" / "demo_m" / "meta.json").unlink()
        bad = check_repo(root)
        assert bad["passed"] is False
        assert any("missing_meta" in e for e in bad["errors"])
