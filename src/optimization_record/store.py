"""Rebuildable SQLite index of validated RunRecord and Model meta.json files."""

from __future__ import annotations

import json
import sqlite3
from collections import defaultdict
from contextlib import closing
from dataclasses import asdict
from pathlib import Path

from .schema import RunRecord, diagnose_bottlenecks

_RUNS_SCHEMA = """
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
    execution_scope TEXT NOT NULL,
    engine_name TEXT NOT NULL,
    engine_version TEXT,
    engine_commit TEXT,
    gpu TEXT NOT NULL,
    batch_size INTEGER NOT NULL,
    latency_ms REAL NOT NULL,
    cold_start_ms REAL NOT NULL,
    inference_ms REAL NOT NULL,
    platform_overhead_ms REAL,
    input_tokens INTEGER NOT NULL DEFAULT 0,
    output_tokens INTEGER NOT NULL,
    reasoning_tokens INTEGER,
    finish_reason TEXT,
    peak_gpu_memory_mib REAL,
    peak_cpu_memory_mib REAL,
    gpu_utilization_pct REAL,
    error_message TEXT,
    bottlenecks_json TEXT NOT NULL,
    techniques_json TEXT NOT NULL,
    metrics_json TEXT NOT NULL,
    quality_json TEXT NOT NULL,
    artifacts_json TEXT NOT NULL,
    stages_json TEXT NOT NULL DEFAULT '[]',
    options_json TEXT NOT NULL
)
"""

_MODELS_SCHEMA = """
CREATE TABLE IF NOT EXISTS models (
    model_key TEXT PRIMARY KEY,
    model_id TEXT NOT NULL,
    model_id_aliases_json TEXT NOT NULL DEFAULT '[]',
    display_name TEXT NOT NULL,
    primary_family TEXT NOT NULL,
    tags_json TEXT NOT NULL,
    modes_json TEXT NOT NULL,
    status TEXT NOT NULL,
    summary TEXT NOT NULL,
    overview_relpath TEXT NOT NULL,
    meta_path TEXT NOT NULL
)
"""

_RUNS_MIGRATIONS: tuple[tuple[str, str], ...] = (
    ("execution_scope", "TEXT NOT NULL DEFAULT 'standalone'"),
    ("platform_overhead_ms", "REAL"),
    ("input_tokens", "INTEGER NOT NULL DEFAULT 0"),
    ("error_message", "TEXT"),
    ("stages_json", "TEXT NOT NULL DEFAULT '[]'"),
)

_MODELS_MIGRATIONS: tuple[tuple[str, str], ...] = (
    ("model_id_aliases_json", "TEXT NOT NULL DEFAULT '[]'"),
)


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
        "execution_scope": run.execution_scope,
        "engine_name": run.engine.name,
        "engine_version": run.engine.version,
        "engine_commit": run.engine.commit,
        "gpu": run.gpu,
        "batch_size": run.batch_size,
        "latency_ms": run.latency_ms,
        "cold_start_ms": run.cold_start_ms,
        "inference_ms": run.inference_ms,
        "platform_overhead_ms": run.platform_overhead_ms,
        "input_tokens": run.input_tokens,
        "output_tokens": run.output_tokens,
        "reasoning_tokens": run.reasoning_tokens,
        "finish_reason": run.finish_reason,
        "peak_gpu_memory_mib": run.peak_gpu_memory_mib,
        "peak_cpu_memory_mib": run.peak_cpu_memory_mib,
        "gpu_utilization_pct": run.gpu_utilization_pct,
        "error_message": run.error_message,
        "bottlenecks_json": json.dumps(diagnose_bottlenecks(run), ensure_ascii=False),
        "techniques_json": json.dumps([asdict(t) for t in run.techniques], ensure_ascii=False, allow_nan=False),
        "metrics_json": json.dumps(run.metrics, ensure_ascii=False, allow_nan=False),
        "quality_json": json.dumps(run.quality, ensure_ascii=False, allow_nan=False),
        "artifacts_json": json.dumps([asdict(a) for a in run.artifacts], ensure_ascii=False, allow_nan=False),
        "stages_json": json.dumps([asdict(s) for s in run.stages], ensure_ascii=False, allow_nan=False),
        "options_json": json.dumps(run.options, ensure_ascii=False, allow_nan=False),
    }


def _ensure_runs_columns(db: sqlite3.Connection) -> None:
    cols = {row[1] for row in db.execute("PRAGMA table_info(runs)")}
    for col_name, col_def in _RUNS_MIGRATIONS:
        if col_name not in cols:
            db.execute(f"ALTER TABLE runs ADD COLUMN {col_name} {col_def}")


def _ensure_models_columns(db: sqlite3.Connection) -> None:
    cols = {row[1] for row in db.execute("PRAGMA table_info(models)")}
    for col_name, col_def in _MODELS_MIGRATIONS:
        if col_name not in cols:
            db.execute(f"ALTER TABLE models ADD COLUMN {col_name} {col_def}")


def sync_runs(db_path: str | Path, runs_root: str | Path) -> int:
    """Upsert all run_record.json files under runs_root in a single transaction."""
    root = Path(runs_root).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    count = 0
    sql = ""
    seen_paths: set[str] = set()
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute(_RUNS_SCHEMA)
        _ensure_runs_columns(db)
        db.execute(_MODELS_SCHEMA)
        _ensure_models_columns(db)
        for path in sorted(root.rglob("run_record.json")):
            if not path.is_file():
                continue
            row = _index_row(path)
            seen_paths.add(row["source_path"])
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

        existing_paths = [r[0] for r in db.execute("SELECT source_path FROM runs")]
        stale_paths: list[str] = []
        for src in existing_paths:
            if src in seen_paths:
                continue
            try:
                src_resolved = Path(src).resolve()
            except OSError:
                stale_paths.append(src)
                continue
            if src_resolved.is_relative_to(root):
                stale_paths.append(src)
        if stale_paths:
            db.executemany("DELETE FROM runs WHERE source_path = ?", [(p,) for p in stale_paths])
    return count


def sync_models(db_path: str | Path, models_root: str | Path) -> int:
    """Upsert all models/*/meta.json files into the models table."""
    root = Path(models_root).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute(_RUNS_SCHEMA)
        _ensure_runs_columns(db)
        db.execute(_MODELS_SCHEMA)
        _ensure_models_columns(db)
        db.execute("DELETE FROM models")
        for meta_path in sorted(root.glob("*/meta.json")):
            if not meta_path.is_file():
                continue
            data = json.loads(meta_path.read_text(encoding="utf-8"))
            model_key = meta_path.parent.name
            aliases = data.get("model_id_aliases") or []
            row = {
                "model_key": model_key,
                "model_id": data["model_id"],
                "model_id_aliases_json": json.dumps(list(aliases), ensure_ascii=False),
                "display_name": data.get("display_name") or model_key,
                "primary_family": data["primary_family"],
                "tags_json": json.dumps(data.get("tags", []), ensure_ascii=False),
                "modes_json": json.dumps(data.get("modes", ["inference"]), ensure_ascii=False),
                "status": data.get("status", "unverified_ref"),
                "summary": data.get("summary", ""),
                "overview_relpath": f"{model_key}/overview.md",
                "meta_path": str(meta_path),
            }
            db.execute(
                """
                INSERT INTO models (
                    model_key, model_id, model_id_aliases_json, display_name, primary_family,
                    tags_json, modes_json, status, summary, overview_relpath, meta_path
                ) VALUES (
                    :model_key, :model_id, :model_id_aliases_json, :display_name, :primary_family,
                    :tags_json, :modes_json, :status, :summary, :overview_relpath, :meta_path
                )
                """,
                row,
            )
            count += 1
    return count


def query_runs(
    db_path: str | Path,
    *,
    model_id: str | None = None,
    architecture_family: str | None = None,
    mode: str | None = None,
    execution_scope: str | None = None,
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
        "execution_scope": execution_scope,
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


def query_models(
    db_path: str | Path,
    *,
    primary_family: str | None = None,
    status: str | None = None,
) -> list[dict]:
    """Query indexed models along with joined run counts and observed GPUs."""
    params: dict[str, str] = {}
    clauses = []
    if primary_family is not None:
        clauses.append("primary_family = :primary_family")
        params["primary_family"] = primary_family
    if status is not None:
        clauses.append("status = :status")
        params["status"] = status
    sql = "SELECT * FROM models"
    if clauses:
        sql += " WHERE " + " AND ".join(clauses)
    sql += " ORDER BY primary_family, model_key"
    with closing(sqlite3.connect(Path(db_path).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        models = [dict(row) for row in db.execute(sql, params)]
        runs = [dict(row) for row in db.execute("SELECT model_id, gpu, record_level, status FROM runs")]

    runs_by_model: dict[str, list[dict]] = defaultdict(list)
    for r in runs:
        runs_by_model[r["model_id"]].append(r)

    for m in models:
        m["tags"] = json.loads(m.pop("tags_json"))
        m["modes"] = json.loads(m.pop("modes_json"))
        if "model_id_aliases_json" in m:
            aliases = json.loads(m.pop("model_id_aliases_json") or "[]")
        else:
            aliases = []
            meta_file = Path(m["meta_path"]) if m.get("meta_path") else None
            if meta_file and meta_file.is_file():
                try:
                    aliases = list(json.loads(meta_file.read_text(encoding="utf-8")).get("model_id_aliases") or [])
                except Exception:
                    aliases = []
        m["model_id_aliases"] = aliases
        matched: list[dict] = []
        seen_ids: set[str] = set()
        for candidate_id in (m["model_id"], *aliases):
            if candidate_id and candidate_id not in seen_ids:
                seen_ids.add(candidate_id)
                matched.extend(runs_by_model.get(candidate_id, []))
        verified_runs = [
            r
            for r in matched
            if r["status"] == "ok" and r["record_level"] in {"verified_run", "analyzed"}
        ]
        verified_gpus = sorted({r["gpu"] for r in verified_runs})
        m["run_count"] = len(verified_runs)
        m["gpus"] = verified_gpus
        m["verified_gpus"] = verified_gpus
    return models


def generate_models_index_md(db_path: str | Path, out_path: str | Path) -> Path:
    """Render models/index.md grouped by architecture family directly from SQLite."""
    models = query_models(db_path)
    grouped: dict[str, list[dict]] = defaultdict(list)
    for m in models:
        grouped[m["primary_family"].upper()].append(m)

    lines = [
        "# Model Optimization Catalog",
        "",
        "> 이 문서는 `uv run optrec sync`로 SQLite 인덱스(`models` + `runs`)에서 자동 생성됩니다. 직접 편집하지 말고 각 모델 폴더의 `meta.json`과 `experiments/`를 갱신하세요.",
        "",
    ]
    for family in sorted(grouped):
        lines.append(f"## {family}")
        lines.append("")
        lines.append("| 모델 | 태그 | 모드 | 상태 | 실측 GPU (건수) | 요약 | 바로가기 |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- |")
        for m in grouped[family]:
            tags = ", ".join(f"`{t}`" for t in m["tags"]) or "—"
            modes = ", ".join(m["modes"])
            gpu_str = (
                f"{', '.join(m['gpus'])} ({m['run_count']})"
                if m["gpus"]
                else (f"— ({m['run_count']})" if m["run_count"] else "—")
            )
            key = m["model_key"]
            links = f"[overview]({key}/overview.md) · [info]({key}/model_info.md) · [issues]({key}/issues.md)"
            lines.append(
                f"| `{key}` | {tags} | {modes} | `{m['status']}` | {gpu_str} | {m['summary']} | {links} |"
            )
        lines.append("")

    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return target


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
        row["stages"] = json.loads(row.pop("stages_json", "[]") or "[]")
    payload = json.dumps({"runs": runs}, ensure_ascii=False, indent=2, allow_nan=False)
    path = Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(payload + "\n", encoding="utf-8")
    return path
