"""Lightweight pre-execution static security & supply-chain audit (stdlib only)."""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

RISKY_WEIGHT_EXTS = frozenset({".pkl", ".pickle", ".ckpt", ".pt", ".pth", ".bin"})
RISKY_EXEC_EXTS = frozenset({".sh", ".bat", ".cmd", ".ps1", ".exe", ".dll"})

SUSPICIOUS_PY_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    ("subprocess", re.compile(r"\bsubprocess\b"), "high"),
    ("os_system_or_popen", re.compile(r"\bos\.(?:system|popen|exec\w*|spawn\w*)\s*\("), "high"),
    ("dynamic_exec_eval", re.compile(r"\b(?:exec|eval|__import__)\s*\("), "high"),
    ("network_client", re.compile(r"\b(?:urllib\.request|requests\.|httpx\.|socket\.socket|curl|wget)\b"), "high"),
    ("base64_decode", re.compile(r"\bbase64\.(?:b64decode|urlsafe_b64decode)\s*\("), "medium"),
    ("env_access", re.compile(r"\bos\.(?:environ|getenv)\b"), "low"),
]

SUSPICIOUS_TEMPLATE_PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    ("jinja_dunder_access", re.compile(r"__(?:class|mro|subclasses|globals|builtins|import)__"), "high"),
    ("prompt_injection_hint", re.compile(r"(?:ignore previous instructions|exfiltrate|http://|https://)", re.I), "medium"),
]


@dataclass(frozen=True)
class AuditFinding:
    severity: str  # "high" | "medium" | "low"
    category: str  # "risky_file" | "python_code" | "chat_template"
    file: str
    rule: str
    detail: str
    line: int | None = None


@dataclass
class AuditReport:
    target: str
    source_type: str  # "local_dir" | "hf_repo"
    revision: str | None = None
    files_scanned: int = 0
    python_files: list[str] = field(default_factory=list)
    findings: list[AuditFinding] = field(default_factory=list)

    @property
    def high_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == "high")

    @property
    def passed(self) -> bool:
        return self.high_count == 0

    def to_dict(self) -> dict[str, Any]:
        return {
            **asdict(self),
            "high_count": self.high_count,
            "passed": self.passed,
        }


def scan_python_text(rel_path: str, text: str) -> list[AuditFinding]:
    findings: list[AuditFinding] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        for rule, pattern, severity in SUSPICIOUS_PY_PATTERNS:
            if pattern.search(line):
                findings.append(
                    AuditFinding(
                        severity=severity,
                        category="python_code",
                        file=rel_path,
                        rule=rule,
                        detail=stripped[:160],
                        line=lineno,
                    )
                )
    return findings


def scan_tokenizer_config(rel_path: str, text: str) -> list[AuditFinding]:
    findings: list[AuditFinding] = []
    try:
        data = json.loads(text)
    except ValueError as exc:
        return [AuditFinding("medium", "chat_template", rel_path, "invalid_json", str(exc))]
    tpl = data.get("chat_template")
    if not isinstance(tpl, str):
        return findings
    for rule, pattern, severity in SUSPICIOUS_TEMPLATE_PATTERNS:
        if pattern.search(tpl):
            findings.append(
                AuditFinding(
                    severity=severity,
                    category="chat_template",
                    file=rel_path,
                    rule=rule,
                    detail="Suspicious pattern detected in chat_template",
                )
            )
    return findings


def _check_filename(rel_path: str) -> list[AuditFinding]:
    ext = Path(rel_path).suffix.lower()
    if ext in RISKY_WEIGHT_EXTS:
        return [
            AuditFinding(
                severity="high",
                category="risky_file",
                file=rel_path,
                rule="pickle_or_unverified_weight",
                detail=f"Prefer .safetensors or .gguf over {ext}",
            )
        ]
    if ext in RISKY_EXEC_EXTS:
        return [
            AuditFinding(
                severity="medium",
                category="risky_file",
                file=rel_path,
                rule="executable_script_or_binary",
                detail=f"Unexpected executable/script file ({ext})",
            )
        ]
    return []


def audit_local_dir(path: str | Path) -> AuditReport:
    """Statically audit a local model/custom-node directory without executing code."""
    root = Path(path).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)

    report = AuditReport(target=str(root), source_type="local_dir")
    for file_path in sorted(root.rglob("*")):
        if not file_path.is_file():
            continue
        rel = file_path.relative_to(root).as_posix()
        if any(part in (".git", "__pycache__", ".venv") for part in file_path.parts):
            continue
        report.files_scanned += 1
        report.findings.extend(_check_filename(rel))
        ext = file_path.suffix.lower()
        if ext == ".py":
            report.python_files.append(rel)
            report.findings.extend(scan_python_text(rel, file_path.read_text(encoding="utf-8", errors="replace")))
        elif file_path.name == "tokenizer_config.json":
            report.findings.extend(scan_tokenizer_config(rel, file_path.read_text(encoding="utf-8", errors="replace")))
    return report


def audit_hf_repo(
    repo_id: str,
    *,
    revision: str | None = None,
    timeout: float = 30.0,
    fetch_json_fn=None,
    fetch_text_fn=None,
) -> AuditReport:
    """Query HF repo file listing (0 weight bytes downloaded) and scan .py/tokenizer_config.json."""
    if fetch_json_fn is None:
        def fetch_json_fn(url: str) -> dict[str, Any]:
            req = urllib.request.Request(url, headers={"User-Agent": "optimization-record-audit/0.1"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.load(resp)
    if fetch_text_fn is None:
        def fetch_text_fn(url: str) -> str:
            req = urllib.request.Request(url, headers={"User-Agent": "optimization-record-audit/0.1"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")

    rev_q = f"/revision/{urllib.parse.quote(revision, safe='')}" if revision else ""
    meta_url = f"https://huggingface.co/api/models/{repo_id}{rev_q}"
    meta = fetch_json_fn(meta_url)
    sha = meta.get("sha") or revision
    siblings = meta.get("siblings") or []

    report = AuditReport(target=repo_id, source_type="hf_repo", revision=sha)
    ref = sha or revision or "main"
    for item in siblings:
        rel = item.get("rfilename") or ""
        if not rel:
            continue
        report.files_scanned += 1
        report.findings.extend(_check_filename(rel))
        raw_url = f"https://huggingface.co/{repo_id}/raw/{ref}/{urllib.parse.quote(rel)}"
        if rel.lower().endswith(".py"):
            report.python_files.append(rel)
            report.findings.extend(scan_python_text(rel, fetch_text_fn(raw_url)))
        elif Path(rel).name == "tokenizer_config.json":
            report.findings.extend(scan_tokenizer_config(rel, fetch_text_fn(raw_url)))
    return report
