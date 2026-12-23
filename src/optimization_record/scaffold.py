"""Deterministic scaffolding and repository integrity checks for optrec CLI."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from typing import Any

from .path_check import check_repository_paths
from .schema import RunRecord

ISSUE_CATEGORIES = (
    "oom",
    "gpu-kernel",
    "cloud",
    "accel-regression",
    "loading-parser",
    "security",
)

REQUIRED_META_KEYS = ("model_id", "primary_family", "status")
REQUIRED_MODEL_DOCS = ("overview.md", "model_info.md", "issues.md")


def init_model(
    model_key: str,
    *,
    model_id: str,
    display_name: str | None = None,
    primary_family: str = "slm",
    tags: list[str] | None = None,
    modes: list[str] | None = None,
    models_root: str | Path = "models",
    overwrite: bool = False,
) -> Path:
    """Create a standardized models/<model_key>/ directory with meta.json and docs."""
    root = Path(models_root) / model_key
    (root / "recipes").mkdir(parents=True, exist_ok=True)
    name = display_name or model_id

    files = {
        "meta.json": json.dumps(
            {
                "model_id": model_id,
                "display_name": name,
                "primary_family": primary_family,
                "tags": list(tags or [primary_family]),
                "modes": list(modes or ["inference"]),
                "status": "unverified_ref",
                "summary": "초기 온보딩 완료 (실측 대기)",
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        "overview.md": (
            f"# {name} — Overview\n\n"
            "> 상세 구동 스펙: [model_info.md](model_info.md) · 트러블슈팅: [issues.md](issues.md)\n\n"
            "## GPU별 검증된 실행 조합\n\n"
            "| GPU | 상태 | 엔진 · 기법 조합 | Peak VRAM | 속도 | 품질 | 레시피 | 실험 HTML |\n"
            "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
            "| *(실측 대기)* | `unverified_ref` | — | — | — | — | — | — |\n"
        ),
        "model_info.md": (
            f"# {name} — Model Info\n\n"
            f"- **모델 ID**: `{model_id}`\n"
            f"- **아키텍처 계열**: `{primary_family}`\n"
            "- **필수 라이브러리 · 로딩 제약**: *(기입)*\n\n"
            "## 외부 웨이트 출처\n\n"
            "| 구분 | 출처 (HF/Git + commit SHA) | 형식 | 상태 |\n"
            "| --- | --- | --- | --- |\n"
            f"| 기본 | `{model_id}` | safetensors | `unverified_ref` |\n"
        ),
        "issues.md": (
            f"# {name} — Issues\n\n"
            "> 구동·최적화·GPU/커널·클라우드·보안/공급망 이슈만 `uv run optrec add-issue`로 기록합니다.\n"
        ),
    }

    for fname, content in files.items():
        target = root / fname
        if overwrite or not target.exists():
            target.write_text(content, encoding="utf-8")
    return root


def add_issue(
    model_key: str,
    *,
    category: str,
    title: str,
    symptom: str,
    cause: str,
    fix: str,
    environment: str = "",
    evidence: str = "",
    status: str = "resolved",
    models_root: str | Path = "models",
    date_str: str | None = None,
) -> Path:
    """Append a structured issue entry to models/<model_key>/issues.md."""
    if category not in ISSUE_CATEGORIES:
        raise ValueError(f"Invalid category '{category}'. Allowed: {', '.join(ISSUE_CATEGORIES)}")
    if not title.strip() or not symptom.strip():
        raise ValueError("title and symptom must be non-empty")

    issues_path = Path(models_root) / model_key / "issues.md"
    if not issues_path.parent.is_dir():
        raise FileNotFoundError(f"Model directory not found: {issues_path.parent}")
    if not issues_path.exists():
        issues_path.write_text(f"# {model_key} — Issues\n", encoding="utf-8")

    day = date_str or dt.date.today().isoformat()
    block_lines = [
        "",
        f"## [{category}] {title.strip()} ({day}, {status})",
    ]
    if environment.strip():
        block_lines.append(f"- **환경 · 버전**: {environment.strip()}")
    block_lines.append(f"- **증상**: {symptom.strip()}")
    block_lines.append(f"- **원인**: {cause.strip()}")
    block_lines.append(f"- **해결 · 대응**: {fix.strip()}")
    if evidence.strip():
        block_lines.append(f"- **근거 · 안전 대안**: {evidence.strip()}")

    existing = issues_path.read_text(encoding="utf-8").rstrip()
    issues_path.write_text(existing + "\n" + "\n".join(block_lines) + "\n", encoding="utf-8")
    return issues_path


def init_experiment(
    exp_id: str,
    *,
    model_id: str,
    gpu: str,
    mode: str = "inference",
    max_rounds: int = 3,
    goal: str = "목표 VRAM·속도·품질 기준을 기입하세요.",
    experiments_root: str | Path = "experiments",
    date_str: str | None = None,
) -> Path:
    """Create experiments/<exp_id>/ with Plan-Gate design.md, loop_state.json, and raw/."""
    if max_rounds < 1:
        raise ValueError("max_rounds must be positive")
    exp_dir = Path(experiments_root) / exp_id
    (exp_dir / "raw").mkdir(parents=True, exist_ok=True)
    day = date_str or dt.date.today().isoformat()

    design_path = exp_dir / "design.md"
    if not design_path.exists():
        design_path.write_text(
            f"# Experiment Design — {exp_id}\n\n"
            f"- **작성일**: {day}\n"
            f"- **대상 모델**: `{model_id}`\n"
            f"- **대상 GPU / 모드**: `{gpu}` / `{mode}`\n"
            f"- **승인 상태**: `[ ]` 사용자 확인 대기 (GPU 사용 전 1회 승인 필수)\n\n"
            "## 1. 목표 및 후보 순서\n"
            f"- 목표: {goal}\n"
            "- R1: *(기본/유력 조합)*\n"
            "- R2: *(개선 후보)*\n\n"
            "## 2. 종료 규칙 (Stop Rules)\n"
            f"- 최대 라운드: `{max_rounds}`회\n"
            "- 성공 기준: *(Peak VRAM <= X GiB, 속도 >= Y, 품질 통과)*\n"
            "- 개선 정체: 연속 2회 개선폭 5% 미만 시 종료\n\n"
            "## 3. 수집 산출물 & 사전 보안 점검\n"
            "- `raw/<run_id>/run_record.json` + 설정 스냅샷 + 필요 시 `artifacts/`\n"
            "- 신규/미고정 리포는 실행 전 `uv run optrec audit` 통과 및 commit SHA 고정\n",
            encoding="utf-8",
        )

    state_path = exp_dir / "loop_state.json"
    if not state_path.exists():
        state = {
            "exp_id": exp_id,
            "model_id": model_id,
            "gpu": gpu,
            "mode": mode,
            "approved": False,
            "status": "pending_approval",
            "max_rounds": max_rounds,
            "current_round": 0,
            "best_run_id": None,
            "stop_reason": None,
            "rounds": [],
        }
        state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return exp_dir


def check_repo(repo_root: str | Path = ".", *, staged_only: bool = False) -> dict[str, Any]:
    """Run portable path check, RunRecord schema validation, and models/ integrity checks."""
    root = Path(repo_root).resolve()
    errors: list[str] = []

    path_res = check_repository_paths(root, staged_only=staged_only)
    if not path_res["passed"]:
        for v in path_res["violations"]:
            errors.append(f"local_path: {v['file']}:{v['line']} ({v['rule']}) -> {v['match']}")

    exp_root = root / "experiments"
    runs_checked = 0
    if exp_root.is_dir():
        for rec_path in sorted(exp_root.rglob("run_record.json")):
            if not rec_path.is_file():
                continue
            runs_checked += 1
            try:
                RunRecord.load(rec_path)
            except Exception as exc:
                errors.append(f"invalid_run_record: {rec_path.relative_to(root).as_posix()}: {exc}")

    models_root = root / "models"
    models_checked = 0
    if models_root.is_dir():
        for mdir in sorted(p for p in models_root.iterdir() if p.is_dir() and not p.name.startswith(".")):
            models_checked += 1
            meta_path = mdir / "meta.json"
            if not meta_path.is_file():
                errors.append(f"missing_meta: models/{mdir.name}/meta.json")
            else:
                try:
                    meta = json.loads(meta_path.read_text(encoding="utf-8"))
                    for k in REQUIRED_META_KEYS:
                        if not meta.get(k):
                            errors.append(f"missing_meta_key: models/{mdir.name}/meta.json missing '{k}'")
                except Exception as exc:
                    errors.append(f"invalid_meta: models/{mdir.name}/meta.json: {exc}")
            for doc in REQUIRED_MODEL_DOCS:
                if not (mdir / doc).is_file():
                    errors.append(f"missing_model_doc: models/{mdir.name}/{doc}")

    return {
        "repo_root": str(root),
        "staged_only": staged_only,
        "path_files_checked": path_res["files_checked"],
        "runs_checked": runs_checked,
        "models_checked": models_checked,
        "error_count": len(errors),
        "passed": len(errors) == 0,
        "errors": errors,
    }
