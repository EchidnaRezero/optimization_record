"""Check tracked, untracked, or staged repository files for hardcoded local/machine paths."""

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

# Common LaTeX macros and JSON newline/tab escapes that follow a single-letter colon (e.g. `f:\\mathbb`, `n:\n`).
_LATEX_AFTER_COLON_RE = re.compile(
    r"^[A-Za-z]:\\{1,2}(?:[\{\[\(\}\]\)]|"
    r"(?:mathbb|mathbf|mathcal|mathrm|mathsf|mathfrak|operatorname|text|textbf|textit|"
    r"frac|sqrt|sum|prod|int|left|right|dots|ldots|cdots|cdot|boxed|begin|end|"
    r"to|in|notin|le|ge|neq|approx|equiv|subset|supset|cup|cap|setminus|times|otimes|"
    r"alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|varphi|chi|psi|omega|"
    r"Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Phi|Psi|Omega|displaystyle|forall|exists)\b)"
)
_JSON_ESCAPE_AFTER_COLON_RE = re.compile(
    r"^[A-Za-z]:\\[nrt](?:$|#|for\b|if\b|elif\b|else\b|def\b|class\b|return\b|import\b|from\b|while\b|try\b|except\b|with\b|pass\b|print\b)"
)


def _is_false_positive_windows_path(matched: str) -> bool:
    """Filter non-path tokens (LaTeX math mappings/linebreaks and JSON escapes) without hiding real Windows paths."""
    tail = matched[2:]
    if not tail or set(tail) <= {"\\", "/"}:
        return True
    if _LATEX_AFTER_COLON_RE.match(matched):
        return True
    if _JSON_ESCAPE_AFTER_COLON_RE.match(matched) and "/" not in tail and "\\" not in tail[1:]:
        return True
    return False


@dataclass(frozen=True)
class PathViolation:
    file: str
    line: int
    rule: str
    redacted_match: str


def _redact_match(rule: str, matched: str) -> str:
    """Return a non-sensitive preview of a matched path without echoing full path or line text."""
    if rule == "windows_drive_path" and len(matched) >= 3:
        return f"{matched[:3]}[REDACTED]"
    if rule == "unix_user_home":
        prefix = "/Users/" if matched.startswith("/Users/") else "/home/"  # path-check: ignore
        return f"{prefix}[REDACTED]"
    if rule == "file_uri_local" and len(matched) >= 11:
        return f"{matched[:11]}[REDACTED]"
    return "[REDACTED]"


def scan_text_for_local_paths(text: str, *, rel_path: str) -> list[PathViolation]:
    if Path(rel_path).suffix.lower() in SKIP_EXTENSIONS:
        return []
    violations: list[PathViolation] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if IGNORE_MARKER in line:
            continue
        for rule, pattern in LOCAL_PATH_PATTERNS:
            for m in pattern.finditer(line):
                matched = m.group(0)
                if any(allowed in matched for allowed in ALLOWED_SUBSTRINGS):
                    continue
                if rule == "windows_drive_path" and _is_false_positive_windows_path(matched):
                    continue
                violations.append(
                    PathViolation(
                        file=rel_path,
                        line=lineno,
                        rule=rule,
                        redacted_match=_redact_match(rule, matched),
                    )
                )
    return violations


def scan_file_for_local_paths(path: Path, *, repo_root: Path) -> list[PathViolation]:
    if not path.is_file() or path.suffix.lower() in SKIP_EXTENSIONS:
        return []
    rel = path.relative_to(repo_root).as_posix()
    text = path.read_text(encoding="utf-8", errors="replace")
    return scan_text_for_local_paths(text, rel_path=rel)


def _list_git_relpaths(repo_root: Path, *, staged_only: bool = False) -> list[str]:
    cmd = (
        ["git", "diff", "--cached", "--name-only", "-z", "--diff-filter=ACMR"]
        if staged_only
        else ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    )
    out = subprocess.check_output(cmd, cwd=str(repo_root))
    relpaths = [entry.decode("utf-8", errors="replace") for entry in out.split(b"\x00") if entry]
    return sorted(set(relpaths))


def list_git_files(repo_root: Path, *, staged_only: bool = False) -> list[Path]:
    return [repo_root / rel for rel in _list_git_relpaths(repo_root, staged_only=staged_only)]


def _read_staged_text(repo_root: Path, rel_path: str) -> str:
    raw = subprocess.check_output(["git", "show", f":{rel_path}"], cwd=str(repo_root))
    return raw.decode("utf-8", errors="replace")


def check_repository_paths(
    repo_root: str | Path,
    *,
    staged_only: bool = False,
    explicit_files: list[str | Path] | None = None,
) -> dict[str, Any]:
    root = Path(repo_root).resolve()
    violations: list[PathViolation] = []
    if explicit_files is not None:
        files = [Path(f).resolve() for f in explicit_files]
        for f in files:
            if f.is_file():
                violations.extend(scan_file_for_local_paths(f, repo_root=root))
        files_checked = len(files)
    elif staged_only:
        relpaths = _list_git_relpaths(root, staged_only=True)
        for rel in relpaths:
            if Path(rel).suffix.lower() in SKIP_EXTENSIONS:
                continue
            text = _read_staged_text(root, rel)
            violations.extend(scan_text_for_local_paths(text, rel_path=rel))
        files_checked = len(relpaths)
    else:
        relpaths = _list_git_relpaths(root, staged_only=False)
        for rel in relpaths:
            f = root / rel
            if f.is_file():
                violations.extend(scan_file_for_local_paths(f, repo_root=root))
        files_checked = len(relpaths)
    return {
        "repo_root": str(root),
        "staged_only": staged_only,
        "files_checked": files_checked,
        "violation_count": len(violations),
        "passed": len(violations) == 0,
        "violations": [asdict(v) for v in violations],
    }
