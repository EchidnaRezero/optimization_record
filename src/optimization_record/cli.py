"""Minimal CLI for optimization_record (`optrec`)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .audit import audit_hf_repo, audit_local_dir
from .drift import check_experiment_drift
from .hub import (
    build_repository,
    load_benchmarks,
    load_techniques,
    query_benchmarks,
    query_catalog,
    query_techniques,
)
from .path_check import check_repository_paths
from .scaffold import start_experiment
from .schema import ExperimentSpec, IssueRecord, RunRecord


def _cmd_start(args: argparse.Namespace) -> int:
    result = start_experiment(
        args.root,
        args.exp_id,
        model_key=args.model,
        gpu=args.gpu,
        benchmark_id=args.bench,
        kind=args.kind,
        model_id=args.model_id,
        family=args.family,
        max_vram_gib=args.max_vram_gib,
        target_primary=args.target_primary,
        note=args.note,
        date_str=args.date,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    errors: list[str] = []
    unplanned: dict[str, list[str]] = {}

    # 1. Validate techniques & benchmarks
    try:
        load_techniques(root)
    except Exception as exc:
        errors.append(f"techniques: {exc}")
    try:
        load_benchmarks(root)
    except Exception as exc:
        errors.append(f"benchmarks: {exc}")

    # 2. Check experiments (schema + expected_files drift)
    exp_root = root / "experiments"
    if exp_root.is_dir():
        targets = (
            [exp_root / args.exp_id]
            if args.exp_id
            else sorted(p for p in exp_root.iterdir() if p.is_dir())
        )
        for exp_dir in targets:
            if not exp_dir.is_dir():
                errors.append(f"experiment not found: {exp_dir.name}")
                continue
            spec_p = exp_dir / "spec.json"
            if not spec_p.is_file():
                errors.append(f"{exp_dir.name}: missing spec.json")
                continue
            try:
                ExperimentSpec.load(spec_p)
            except Exception as exc:
                errors.append(f"{exp_dir.name}/spec.json: {exc}")
            drift = check_experiment_drift(exp_dir)
            if not drift.passed:
                unplanned[drift.exp_id] = drift.unplanned_files
            if (exp_dir / "raw").is_dir():
                for rp in sorted((exp_dir / "raw").glob("*/run.json")):
                    try:
                        RunRecord.load(rp)
                    except Exception as exc:
                        errors.append(f"{rp.relative_to(root).as_posix()}: {exc}")

    # 3. Validate issues
    issues_root = root / "issues"
    if issues_root.is_dir():
        for ip in sorted(issues_root.glob("*/issue.json")):
            try:
                IssueRecord.load(ip)
            except Exception as exc:
                errors.append(f"{ip.relative_to(root).as_posix()}: {exc}")

    # 4. Path check (skip when repo has no git dir, e.g. tmp test)
    path_res: dict[str, Any] = {"passed": True, "violation_count": 0, "violations": []}
    if (root / ".git").exists():
        path_res = check_repository_paths(root, staged_only=args.staged)
        if not path_res["passed"]:
            errors.append(f"hardcoded local paths detected: {path_res['violation_count']}")

    passed = (len(errors) == 0) and (len(unplanned) == 0)
    payload = {
        "passed": passed,
        "unplanned_files": unplanned,
        "schema_and_repo_errors": errors,
        "path_check": path_res,
    }
    if unplanned:
        print("[UNPLANNED_FILES] Move unexpected files to issues/<exp_id>/ and delegate to issue-worker.")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if passed else 2


def _cmd_build(args: argparse.Namespace) -> int:
    result = build_repository(args.root, only_exp_id=args.exp_id)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def _cmd_query(args: argparse.Namespace) -> int:
    if args.target == "techniques":
        rows = query_techniques(
            args.root,
            depth=args.depth,
            runtime=args.runtime,
            category=args.category,
        )
    elif args.target == "benchmarks":
        rows = query_benchmarks(
            args.root,
            level=args.level or args.depth,
            modality=args.modality,
            mode=args.mode,
        )
    else:
        rows = query_catalog(
            args.root,
            model_key=args.model,
            family=args.family,
            gpu=args.gpu,
            benchmark_id=args.bench,
            depth=args.depth,
            quant=args.quant,
            weights_format=args.weights_format,
            technique=args.technique,
        )
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


def _cmd_audit(args: argparse.Namespace) -> int:
    report = audit_hf_repo(args.target, revision=args.revision) if args.hf else audit_local_dir(args.target)
    print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
    return 0 if report.passed else 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="optrec", description="optimization_record CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_start = sub.add_parser("start", help="Create experiments/<exp_id>/ and issues/<exp_id>/")
    p_start.add_argument("exp_id", help="Experiment ID (e.g. 20270101_krea2_l4_ec)")
    p_start.add_argument("--model", required=True, help="Model key under models/ (e.g. krea2)")
    p_start.add_argument("--gpu", required=True, help="Target GPU label (e.g. 'NVIDIA L4 24GB')")
    p_start.add_argument("--bench", required=True, help="Benchmark ID under bench_templates/")
    p_start.add_argument("--kind", choices=["baseline", "challenger"], default="challenger")
    p_start.add_argument("--model-id", default=None, help="Canonical HF/model ID")
    p_start.add_argument("--family", default=None, help="Model family tag (e.g. qwen, moss, krea)")
    p_start.add_argument("--max-vram-gib", type=float, default=None)
    p_start.add_argument("--target-primary", type=float, default=None)
    p_start.add_argument("--note", default="")
    p_start.add_argument("--date", default=None)
    p_start.add_argument("--root", default=".")
    p_start.set_defaults(func=_cmd_start)

    p_check = sub.add_parser("check", help="Check unplanned file drift, JSON schemas, and local paths")
    p_check.add_argument("exp_id", nargs="?", default=None, help="Optional single experiment ID")
    p_check.add_argument("--staged", action="store_true", help="Check staged git files only")
    p_check.add_argument("--root", default=".")
    p_check.set_defaults(func=_cmd_check)

    p_build = sub.add_parser("build", help="Build report.md, issue.md, and models/ hub catalog")
    p_build.add_argument("exp_id", nargs="?", default=None, help="Optional single experiment ID for report.md")
    p_build.add_argument("--root", default=".")
    p_build.set_defaults(func=_cmd_build)

    p_query = sub.add_parser("query", help="Query models/catalog.json, techniques/catalog.json, or bench_templates/")
    p_query.add_argument("--target", choices=["hub", "techniques", "benchmarks"], default="hub")
    p_query.add_argument("--model", default=None)
    p_query.add_argument("--family", default=None)
    p_query.add_argument("--gpu", default=None)
    p_query.add_argument("--bench", default=None)
    p_query.add_argument("--depth", default=None, help="Diagnostic depth D1..D6")
    p_query.add_argument("--level", default=None, help="Benchmark level D1..D6")
    p_query.add_argument("--modality", default=None, help="Benchmark modality (common, image, text, ...)")
    p_query.add_argument("--mode", default=None, help="Benchmark mode (inference, micro_train)")
    p_query.add_argument("--quant", default=None, help="Filter hub by weights.quant")
    p_query.add_argument("--format", dest="weights_format", default=None, help="Filter hub by weights.format")
    p_query.add_argument("--technique", default=None, help="Filter hub by technique ID")
    p_query.add_argument("--category", default=None, help="Filter techniques by category")
    p_query.add_argument("--runtime", default=None)
    p_query.add_argument("--root", default=".")
    p_query.set_defaults(func=_cmd_query)

    p_aud = sub.add_parser("audit", help="Static security scan for local dirs or Hugging Face repos")
    p_aud.add_argument("target", help="Local path or HF repo_id (with --hf)")
    p_aud.add_argument("--hf", action="store_true")
    p_aud.add_argument("--revision", default=None)
    p_aud.set_defaults(func=_cmd_audit)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
