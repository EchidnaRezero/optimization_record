"""Offline tests for local/.env resolution and optrec check-paths."""

from __future__ import annotations

import tempfile
from pathlib import Path

from optimization_record.env import load_local_env, resolve_setting
from optimization_record.path_check import check_repository_paths


def test_local_env_loader_and_resolution(monkeypatch):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "pyproject.toml").write_text("[project]\nname='x'\n", encoding="utf-8")
        (root / "local").mkdir()
        (root / "local" / ".env").write_text(
            "# comment\nDESIGN_TEMPLATE_DIR=/opt/tpl\n",
            encoding="utf-8",
        )
        assert load_local_env(root) == {"DESIGN_TEMPLATE_DIR": "/opt/tpl"}
        monkeypatch.delenv("DESIGN_TEMPLATE_DIR", raising=False)
        assert resolve_setting("DESIGN_TEMPLATE_DIR", repo_root=root) == "/opt/tpl"
        monkeypatch.setenv("DESIGN_TEMPLATE_DIR", "/env/tpl")
        assert resolve_setting("DESIGN_TEMPLATE_DIR", repo_root=root) == "/env/tpl"
        assert resolve_setting("DESIGN_TEMPLATE_DIR", explicit="/arg/tpl", repo_root=root) == "/arg/tpl"


def test_check_repository_paths_detects_local_paths():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        clean = root / "clean.md"
        clean.write_text("Use {{DESIGN_TEMPLATE_DIR}} via local/.env\n", encoding="utf-8")
        bad = root / "bad.md"
        bad.write_text("Hardcoded " + "C:" + "\\Projects\\secret\\file.txt\n", encoding="utf-8")  # path-check: ignore

        res_clean = check_repository_paths(root, explicit_files=[clean])
        assert res_clean["passed"] is True
        assert res_clean["violation_count"] == 0

        res_bad = check_repository_paths(root, explicit_files=[bad])
        assert res_bad["passed"] is False
        assert res_bad["violation_count"] == 1
        assert res_bad["violations"][0]["rule"] == "windows_drive_path"
