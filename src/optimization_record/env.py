"""Load machine-specific settings from environment variables or local/.env."""

from __future__ import annotations

import os
from pathlib import Path


def _find_repo_root(start: Path | None = None) -> Path:
    cur = (start or Path.cwd()).resolve()
    for candidate in (cur, *cur.parents):
        if (candidate / "pyproject.toml").is_file() or (candidate / ".git").exists():
            return candidate
    return cur


def load_local_env(repo_root: str | Path | None = None) -> dict[str, str]:
    """Read key=value pairs from <repo_root>/local/.env if present."""
    root = Path(repo_root).resolve() if repo_root else _find_repo_root()
    env_file = root / "local" / ".env"
    if not env_file.is_file():
        return {}
    values: dict[str, str] = {}
    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            values[key] = val
    return values


def resolve_setting(
    name: str,
    *,
    explicit: str | Path | None = None,
    repo_root: str | Path | None = None,
) -> str | None:
    """Resolve a setting in order: explicit arg -> process env -> local/.env."""
    if explicit is not None and str(explicit).strip():
        return str(explicit).strip()
    env_val = os.environ.get(name, "").strip()
    if env_val:
        return env_val
    return load_local_env(repo_root).get(name) or None
