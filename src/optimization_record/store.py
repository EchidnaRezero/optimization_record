"""Rebuildable SQLite index of validated RunRecord JSON files."""

from __future__ import annotations

import json
import sqlite3
from contextlib import closing
from dataclasses import asdict
from pathlib import Path

from .schema import RunRecord, diagnose_bottlenecks

_SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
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


def _index_row(path: Path) -> dict:
    run = RunRecord.load(path)
    return {
        "source_path": str(path),
        "source_mtime_ns": path.stat().st_mtime_ns,
        "run_id": run.run_id or path.parent.name,
        "baseline_run_id": run.baseline_run_id,
        "model_id": run.model_id,
        "architecture_family": run.architecture_family,
        "mode": run.mode,
        "backend_type": run.backend_type,
        "record_level": run.record_level,
        "status": run.status,
        "engine_name": run.engine.name,
        "engine_version": run.engine.version,
        "engine_commit": run.engine.commit,
        "gpu": run.gpu,
        "batch_size": run.batch_size,
        "latency_ms": run.latency_ms,
        "cold_start_ms": run.cold_start_ms,
        "inference_ms": run.inference_ms,
        "output_tokens": run.output_tokens,
        "reasoning_tokens": run.reasoning_tokens,
        "finish_reason": run.finish_reason,
        "peak_gpu_memory_mib": run.peak_gpu_memory_mib,
        "peak_cpu_memory_mib": run.peak_cpu_memory_mib,
        "gpu_utilization_pct": run.gpu_utilization_pct,
        "bottlenecks_json": json.dumps(diagnose_bottlenecks(run), ensure_ascii=False),
        "techniques_json": json.dumps([asdict(t) for t in run.techniques], ensure_ascii=False, allow_nan=False),
        "metrics_json": json.dumps(run.metrics, ensure_ascii=False, allow_nan=False),
        "quality_json": json.dumps(run.quality, ensure_ascii=False, allow_nan=False),
        "artifacts_json": json.dumps([asdict(a) for a in run.artifacts], ensure_ascii=False, allow_nan=False),
        "options_json": json.dumps(run.options, ensure_ascii=False, allow_nan=False),
    }


def sync_runs(db_path: str | Path, runs_root: str | Path) -> int:
    """Upsert all run_record.json files under runs_root in a single transaction."""
    root = Path(runs_root).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    count = 0
    sql = ""
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute(_SCHEMA)
        for path in sorted(root.rglob("run_record.json")):
            if not path.is_file():
                continue
            row = _index_row(path)
            if count == 0:
                columns = ", ".join(row)
                values = ", ".join(f":{key}" for key in row)
                updates = ", ".join(
                    f"{key} = excluded.{key}" for key in row if key != "source_path"
                )
                sql = (
                    f"INSERT INTO runs ({columns}) VALUES ({values}) "
                    f"ON CONFLICT(source_path) DO UPDATE SET {updates}"
                )
            db.execute(sql, row)
            count += 1
    return count


def query_runs(
    db_path: str | Path,
    *,
    model_id: str | None = None,
    architecture_family: str | None = None,
    mode: str | None = None,
    gpu: str | None = None,
    engine_name: str | None = None,
    record_level: str | None = None,
    status: str | None = None,
) -> list[dict]:
    """Query indexed runs ordered by recency, then throughput."""
    filters = {
        "model_id": model_id,
        "architecture_family": architecture_family,
        "mode": mode,
        "gpu": gpu,
        "engine_name": engine_name,
        "record_level": record_level,
        "status": status,
    }
    params = {key: value for key, value in filters.items() if value is not None}
    sql = "SELECT * FROM runs"
    if params:
        sql += " WHERE " + " AND ".join(f"{key} = :{key}" for key in params)
    sql += """
        ORDER BY source_mtime_ns DESC,
                 1000.0 * output_tokens / NULLIF(inference_ms, 0) DESC,
                 source_path
    """
    with closing(sqlite3.connect(Path(db_path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute(sql, params)]


def export_catalog_json(db_path: str | Path, out_path: str | Path) -> Path:
    """Publish measurements without local paths, file timestamps, or raw options."""
    runs = query_runs(db_path)
    for row in runs:
        del row["source_path"], row["source_mtime_ns"], row["options_json"]
        row["bottlenecks"] = json.loads(row.pop("bottlenecks_json"))
        row["techniques"] = json.loads(row.pop("techniques_json"))
        row["metrics"] = json.loads(row.pop("metrics_json"))
        row["quality"] = json.loads(row.pop("quality_json"))
        row["artifacts"] = json.loads(row.pop("artifacts_json"))
    payload = json.dumps({"runs": runs}, ensure_ascii=False, indent=2, allow_nan=False)
    path = Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(payload + "\n", encoding="utf-8")
    return path
