"""Check tracked or staged repository files for hardcoded local/machine paths."""

from __future__ import annotations

import re
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

# Patterns that should never appear in committed repository files.
LOCAL_PATH_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("windows_drive_path", re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]:[\\/](?![\^*?\[\]])[^\s\"'`<>|]+")),
    ("unix_user_home", re.compile(r"(?<![A-Za-z0-9_])(?:/Users/|/home/)[^\s\"'`<>|]+")),  # path-check: ignore
    ("file_uri_local", re.compile(r"file:///[A-Za-z]:/", re.I)),
]

IGNORE_MARKER = "path-check: ignore"
SKIP_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".pdf", ".mp4", ".sqlite", ".db"})
# Keep Windows system OpenSSH binary path allowed only if explicitly marked, or avoid in general files.
ALLOWED_SUBSTRINGS = (
    "C:/Windows/System32/OpenSSH/ssh.exe",  # path-check: ignore
    "C:\\Windows\\System32\\OpenSSH\\ssh.exe",  # path-check: ignore
)


@dataclass(frozen=True)
class PathViolation:
    file: str
    line: int
    rule: str
    match: str
    snippet: str


def scan_file_for_local_paths(path: Path, *, repo_root: Path) -> list[PathViolation]:
    if not path.is_file() or path.suffix.lower() in SKIP_EXTENSIONS:
        return []
    rel = path.relative_to(repo_root).as_posix()
    text = path.read_text(encoding="utf-8", errors="replace")
    violations: list[PathViolation] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if IGNORE_MARKER in line:
            continue
        for rule, pattern in LOCAL_PATH_PATTERNS:
            for m in pattern.finditer(line):
                matched = m.group(0)
                if any(allowed in matched for allowed in ALLOWED_SUBSTRINGS):
                    continue
                violations.append(
                    PathViolation(
                        file=rel,
                        line=lineno,
                        rule=rule,
                        match=matched,
                        snippet=line.strip()[:160],
                    )
                )
    return violations


def list_git_files(repo_root: Path, *, staged_only: bool = False) -> list[Path]:
    cmd = (
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"]
        if staged_only
        else ["git", "ls-files"]
    )
    out = subprocess.check_output(cmd, cwd=str(repo_root), text=True, encoding="utf-8")
    return [repo_root / line.strip() for line in out.splitlines() if line.strip()]


def check_repository_paths(
    repo_root: str | Path,
    *,
    staged_only: bool = False,
    explicit_files: list[str | Path] | None = None,
) -> dict[str, Any]:
    root = Path(repo_root).resolve()
    files = (
        [Path(f).resolve() for f in explicit_files]
        if explicit_files is not None
        else list_git_files(root, staged_only=staged_only)
    )
    violations: list[PathViolation] = []
    for f in files:
        if f.is_file():
            violations.extend(scan_file_for_local_paths(f, repo_root=root))
    return {
        "repo_root": str(root),
        "staged_only": staged_only,
        "files_checked": len(files),
        "violation_count": len(violations),
        "passed": len(violations) == 0,
        "violations": [asdict(v) for v in violations],
    }
