"""Detect unplanned files outside spec.json expected_files manifest."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from fnmatch import fnmatch
from pathlib import Path
from typing import Any

from .schema import DEFAULT_EXPECTED_FILES, ExperimentSpec


@dataclass(frozen=True)
class DriftReport:
    exp_id: str
    exp_dir: str
    unplanned_files: list[str]
    passed: bool

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _matches_any(rel_posix: str, patterns: list[str]) -> bool:
    for pat in patterns:
        if fnmatch(rel_posix, pat):
            return True
    return False


def check_experiment_drift(exp_dir: str | Path) -> DriftReport:
    """Check whether <exp_dir> contains any file outside spec.expected_files."""
    root = Path(exp_dir).resolve()
    spec_path = root / "spec.json"
    if spec_path.is_file():
        spec = ExperimentSpec.load(spec_path)
        patterns = spec.expected_files
        exp_id = spec.exp_id
    else:
        patterns = list(DEFAULT_EXPECTED_FILES)
        exp_id = root.name

    unplanned: list[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if not _matches_any(rel, patterns):
            unplanned.append(rel)

    return DriftReport(
        exp_id=exp_id,
        exp_dir=root.as_posix(),
        unplanned_files=unplanned,
        passed=len(unplanned) == 0,
    )
