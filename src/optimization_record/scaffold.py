"""Scaffolding for optrec start (creates experiments/<exp_id>/ and issues/<exp_id>/ together)."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

from .schema import DEFAULT_EXPECTED_FILES, ExperimentSpec


def _find_current_champion(
    repo_root: Path, *, model_key: str, gpu: str, benchmark_id: str
) -> tuple[str | None, str | None, dict[str, Any] | None]:
    state_path = repo_root / "models" / model_key / "state.json"
    if not state_path.is_file():
        return None, None, None
    state = json.loads(state_path.read_text(encoding="utf-8"))
    family = state.get("family")
    model_ids = state.get("model_ids") or []
    model_id = model_ids[0] if model_ids else None
    for slot in state.get("slots", []):
        if slot.get("gpu") == gpu and slot.get("benchmark_id") == benchmark_id:
            champ = slot.get("champion")
            if champ:
                pm_key = slot.get("primary_metric", "warm_s")
                return family, model_id, {
                    "exp_id": champ["exp_id"],
                    "run_id": champ["run_id"],
                    "primary_value": champ.get("metrics", {}).get(pm_key),
                    "peak_vram_gib": champ.get("metrics", {}).get("peak_vram_gib"),
                }
    return family, model_id, None


def start_experiment(
    repo_root: str | Path,
    exp_id: str,
    *,
    model_key: str,
    gpu: str,
    benchmark_id: str,
    kind: str = "challenger",
    model_id: str | None = None,
    family: str | None = None,
    max_vram_gib: float | None = None,
    target_primary: float | None = None,
    note: str = "",
    date_str: str | None = None,
) -> dict[str, str]:
    """Create experiments/<exp_id>/ (spec.json, raw/) and matching issues/<exp_id>/."""
    root = Path(repo_root).resolve()
    exp_dir = root / "experiments" / exp_id
    issue_dir = root / "issues" / exp_id

    if exp_dir.exists():
        raise FileExistsError(f"Experiment directory already exists: {exp_dir}")

    inferred_family, inferred_model_id, champion_ref = _find_current_champion(
        root, model_key=model_key, gpu=gpu, benchmark_id=benchmark_id
    )
    resolved_model_id = model_id or inferred_model_id or model_key
    resolved_family = family or inferred_family

    budget: dict[str, Any] = {}
    if max_vram_gib is not None:
        budget["max_vram_gib"] = max_vram_gib
    if target_primary is not None:
        budget["target_primary"] = target_primary

    spec = ExperimentSpec(
        exp_id=exp_id,
        kind=kind,
        model_key=model_key,
        model_id=resolved_model_id,
        family=resolved_family,
        gpu=gpu,
        benchmark_id=benchmark_id,
        date=date_str or dt.date.today().isoformat(),
        champion_ref=champion_ref,
        budget=budget,
        planned_changes=[],
        expected_files=list(DEFAULT_EXPECTED_FILES),
        note=note,
    )

    (exp_dir / "raw").mkdir(parents=True, exist_ok=True)
    spec_path = spec.save(exp_dir / "spec.json")
    issue_dir.mkdir(parents=True, exist_ok=True)

    return {
        "exp_dir": exp_dir.as_posix(),
        "spec_path": spec_path.as_posix(),
        "issue_dir": issue_dir.as_posix(),
        "champion_loaded": "yes" if champion_ref else "no",
    }
