"""Command-line interface for optimization_record (`optrec`)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .audit import audit_hf_repo, audit_local_dir
from .env import resolve_setting
from .path_check import check_repository_paths
from .report import render_report_html
from .scaffold import ISSUE_CATEGORIES, add_issue, check_repo, init_experiment, init_model
from .schema import RunRecord
from .store import (
    export_catalog_json,
    generate_models_index_md,
    query_models,
    query_runs,
    sync_models,
    sync_runs,
)


def _cmd_validate(args: argparse.Namespace) -> int:
    target = Path(args.path)
    files = [target] if target.is_file() else sorted(target.rglob("run_record.json"))
    if not files:
        print(f"No run_record.json found under {target}")
        return 1
    for path in files:
        RunRecord.load(path)
    print(f"OK: validated {len(files)} run_record.json file(s)")
    return 0


def _cmd_sync(args: argparse.Namespace) -> int:
    run_count = sync_runs(args.db, args.runs_root)
    print(f"Synced {run_count} run(s) into {args.db}")
    models_root = Path(args.models_root)
    if models_root.is_dir():
        model_count = sync_models(args.db, models_root)
        print(f"Synced {model_count} model(s) into {args.db}")
        if args.index_out:
            idx = generate_models_index_md(args.db, args.index_out)
            print(f"Generated model index -> {idx}")
    if args.catalog_out:
        out = export_catalog_json(args.db, args.catalog_out)
        print(f"Exported catalog JSON -> {out}")
    return 0


def _cmd_query(args: argparse.Namespace) -> int:
    if args.target == "models":
        rows = query_models(
            args.db,
            primary_family=args.arch,
            status=args.status,
        )
    else:
        rows = query_runs(
            args.db,
            model_id=args.model,
            architecture_family=args.arch,
            mode=args.mode,
            execution_scope=args.scope,
            gpu=args.gpu,
            engine_name=args.engine,
            record_level=args.record_level,
            status=args.status,
        )
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


def _cmd_report(args: argparse.Namespace) -> int:
    config_path, html_path = render_report_html(
        args.exp_dir,
        design_template_dir=args.design_template_dir,
        out_path=args.out,
        config_only=args.config_only,
        title=args.title,
        purpose_text=args.purpose,
        date_str=args.date,
    )
    print(f"Config -> {config_path}")
    if html_path is not None:
        print(f"HTML   -> {html_path}")
    return 0


def _cmd_audit(args: argparse.Namespace) -> int:
    if args.hf:
        report = audit_hf_repo(args.target, revision=args.revision)
    else:
        report = audit_local_dir(args.target)
    print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
    return 0 if report.passed else 2


def _cmd_check_paths(args: argparse.Namespace) -> int:
    result = check_repository_paths(args.root, staged_only=args.staged)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 2


def _cmd_init_model(args: argparse.Namespace) -> int:
    tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else None
    modes = [m.strip() for m in args.modes.split(",") if m.strip()] if args.modes else None
    path = init_model(
        args.model_key,
        model_id=args.model_id,
        display_name=args.display_name,
        primary_family=args.arch,
        tags=tags,
        modes=modes,
        models_root=args.models_root,
    )
    print(f"Initialized model -> {path}")
    return 0


def _cmd_add_issue(args: argparse.Namespace) -> int:
    path = add_issue(
        args.model_key,
        category=args.category,
        title=args.title,
        symptom=args.symptom,
        cause=args.cause,
        fix=args.fix,
        environment=args.env or "",
        evidence=args.evidence or "",
        status=args.status,
        models_root=args.models_root,
        date_str=args.date,
    )
    print(f"Appended issue -> {path}")
    return 0


def _cmd_init_exp(args: argparse.Namespace) -> int:
    path = init_experiment(
        args.exp_id,
        model_id=args.model_id,
        gpu=args.gpu,
        mode=args.mode,
        max_rounds=args.max_rounds,
        goal=args.goal,
        experiments_root=args.experiments_root,
        date_str=args.date,
    )
    print(f"Initialized experiment -> {path}")
    return 0


def _cmd_check_repo(args: argparse.Namespace) -> int:
    result = check_repo(args.root, staged_only=args.staged)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="optrec", description="optimization_record CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    default_db = resolve_setting("RUNS_DB_PATH") or "local/runs.sqlite"

    p_val = sub.add_parser("validate", help="Validate run_record.json file(s)")
    p_val.add_argument("path", help="File or directory to validate")
    p_val.set_defaults(func=_cmd_validate)

    p_sync = sub.add_parser("sync", help="Sync raw runs and model meta.json into SQLite")
    p_sync.add_argument("--runs-root", default="experiments", help="Root directory containing raw runs")
    p_sync.add_argument("--models-root", default="models", help="Root directory containing models/*/meta.json")
    p_sync.add_argument("--db", default=default_db, help="SQLite DB path")
    p_sync.add_argument("--index-out", default="models/index.md", help="Output path for generated models/index.md")
    p_sync.add_argument("--catalog-out", default=None, help="Optional catalog JSON output path")
    p_sync.set_defaults(func=_cmd_sync)

    p_q = sub.add_parser("query", help="Query indexed runs or models from SQLite")
    p_q.add_argument("--target", choices=["runs", "models"], default="runs")
    p_q.add_argument("--db", default=default_db)
    p_q.add_argument("--model", default=None)
    p_q.add_argument("--arch", default=None)
    p_q.add_argument("--mode", default=None)
    p_q.add_argument("--scope", default=None)
    p_q.add_argument("--gpu", default=None)
    p_q.add_argument("--engine", default=None)
    p_q.add_argument("--record-level", default=None)
    p_q.add_argument("--status", default=None)
    p_q.set_defaults(func=_cmd_query)

    p_rep = sub.add_parser("report", help="Generate design_template config and standalone report.html")
    p_rep.add_argument("exp_dir", help="Experiment directory containing raw/")
    p_rep.add_argument("--out", default=None, help="Output HTML path (default: <exp_dir>/report.html)")
    p_rep.add_argument("--design-template-dir", default=None, help="Path to design_template repo")
    p_rep.add_argument("--config-only", action="store_true", help="Write report_config.json without invoking Node")
    p_rep.add_argument("--title", default=None)
    p_rep.add_argument("--purpose", default=None)
    p_rep.add_argument("--date", default=None)
    p_rep.set_defaults(func=_cmd_report)

    p_aud = sub.add_parser("audit", help="Static security & supply-chain scan for local dirs or HF repos")
    p_aud.add_argument("target", help="Local directory path or Hugging Face repo_id (with --hf)")
    p_aud.add_argument("--hf", action="store_true", help="Treat target as a Hugging Face model repo_id")
    p_aud.add_argument("--revision", default=None, help="Optional HF commit SHA or branch")
    p_aud.set_defaults(func=_cmd_audit)

    p_chk = sub.add_parser("check-paths", help="Fail if tracked/staged files contain hardcoded local paths")
    p_chk.add_argument("--root", default=".", help="Repository root directory")
    p_chk.add_argument("--staged", action="store_true", help="Inspect only git-staged files (for pre-commit)")
    p_chk.set_defaults(func=_cmd_check_paths)

    p_im = sub.add_parser("init-model", help="Scaffold a standardized models/<model_key>/ directory")
    p_im.add_argument("model_key", help="Folder slug under models/ (e.g. flux_dev)")
    p_im.add_argument("--model-id", required=True, help="Canonical model ID (e.g. black-forest-labs/FLUX.1-dev)")
    p_im.add_argument("--display-name", default=None)
    p_im.add_argument("--arch", default="slm", help="Primary architecture family (slm, vlm, vla, dit, custom)")
    p_im.add_argument("--tags", default=None, help="Comma-separated tags")
    p_im.add_argument("--modes", default="inference", help="Comma-separated modes (inference,train)")
    p_im.add_argument("--models-root", default="models")
    p_im.set_defaults(func=_cmd_init_model)

    p_ai = sub.add_parser("add-issue", help="Append a standardized issue entry to models/<model_key>/issues.md")
    p_ai.add_argument("model_key", help="Folder slug under models/")
    p_ai.add_argument("--category", required=True, choices=ISSUE_CATEGORIES)
    p_ai.add_argument("--title", required=True)
    p_ai.add_argument("--symptom", required=True)
    p_ai.add_argument("--cause", required=True)
    p_ai.add_argument("--fix", required=True)
    p_ai.add_argument("--env", default=None, help="GPU, CUDA, engine version, commit SHA")
    p_ai.add_argument("--evidence", default=None, help="Log/experiment link or safe alternative repo")
    p_ai.add_argument("--status", default="resolved")
    p_ai.add_argument("--date", default=None)
    p_ai.add_argument("--models-root", default="models")
    p_ai.set_defaults(func=_cmd_add_issue)

    p_ie = sub.add_parser("init-exp", help="Scaffold experiments/<exp_id>/ with design.md, loop_state.json, raw/")
    p_ie.add_argument("exp_id", help="Experiment ID (e.g. flux-dev__l4__2026-12)")
    p_ie.add_argument("--model-id", required=True)
    p_ie.add_argument("--gpu", required=True)
    p_ie.add_argument("--mode", default="inference", choices=["inference", "train"])
    p_ie.add_argument("--max-rounds", type=int, default=3)
    p_ie.add_argument("--goal", default="목표 VRAM·속도·품질 기준을 기입하세요.")
    p_ie.add_argument("--date", default=None)
    p_ie.add_argument("--experiments-root", default="experiments")
    p_ie.set_defaults(func=_cmd_init_exp)

    p_cr = sub.add_parser("check-repo", help="Run full repo integrity check (paths + runs + models)")
    p_cr.add_argument("--root", default=".")
    p_cr.add_argument("--staged", action="store_true")
    p_cr.set_defaults(func=_cmd_check_repo)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
