"""Offline tests for optrec path check."""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

from optimization_record.path_check import check_repository_paths


def test_check_repository_paths_detects_local_paths_and_redacts_output():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        clean = root / "clean.md"
        clean.write_text("Use relative paths like models/krea2/recipes/run.sh\n", encoding="utf-8")
        bad = root / "bad.md"
        secret_marker = "TOP_SECRET_VALUE_123"
        bad.write_text(
            "Hardcoded " + "C:" + "\\Projects\\secret\\file.txt " + secret_marker + "\n",  # path-check: ignore
            encoding="utf-8",
        )

        res_clean = check_repository_paths(root, explicit_files=[clean])
        assert res_clean["passed"] is True
        assert res_clean["violation_count"] == 0

        res_bad = check_repository_paths(root, explicit_files=[bad])
        assert res_bad["passed"] is False
        assert res_bad["violation_count"] == 1
        violation = res_bad["violations"][0]
        assert violation["rule"] == "windows_drive_path"
        assert violation["redacted_match"].endswith("[REDACTED]")
        assert "snippet" not in violation
        assert secret_marker not in str(res_bad)


def test_check_repository_paths_includes_untracked_and_reads_staged_blob():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["git", "init"], cwd=str(root), check=True, capture_output=True)

        # Untracked file should be scanned in normal (non-staged) mode
        untracked = root / "untracked.md"
        untracked.write_text("Path " + "D:" + "\\private\\data.txt\n", encoding="utf-8")  # path-check: ignore
        res_all = check_repository_paths(root, staged_only=False)
        assert res_all["passed"] is False
        assert res_all["violations"][0]["file"] == "untracked.md"

        # Stage a bad file, then overwrite working tree to be clean:
        # --staged must still catch the staged blob content.
        staged = root / "staged.md"
        staged.write_text("Path " + "C:" + "\\Users\\alice\\note.txt\n", encoding="utf-8")  # path-check: ignore
        subprocess.run(["git", "add", "staged.md"], cwd=str(root), check=True, capture_output=True)
        staged.write_text("Clean working tree text\n", encoding="utf-8")

        res_staged = check_repository_paths(root, staged_only=True)
        assert res_staged["passed"] is False
        assert res_staged["violations"][0]["file"] == "staged.md"


def test_check_repository_paths_ignores_latex_and_json_escapes_but_catches_real_paths():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        math_json = root / "math_answers.json"
        math_json.write_text(
            '{"response": "Let $T:\\\\mathbb{R}^n \\\\to \\\\mathbb{R}^n$ and $y:\\\\psi(y)\\\\le 1$ C:\\\\", '  # path-check: ignore
            '"code": "for x in n:\\nfor j in b:\\n# comment\\n"}\n',  # path-check: ignore
            encoding="utf-8",
        )
        res_math = check_repository_paths(root, explicit_files=[math_json])
        assert res_math["passed"] is True
        assert res_math["violation_count"] == 0

        real_json = root / "real_path.json"
        real_json.write_text(
            '{"path": "C:' + '\\\\new_folder\\\\secret.txt"}\n',  # path-check: ignore
            encoding="utf-8",
        )
        res_real = check_repository_paths(root, explicit_files=[real_json])
        assert res_real["passed"] is False
        assert res_real["violation_count"] == 1
