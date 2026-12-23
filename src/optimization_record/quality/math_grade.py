"""Offline math answer extraction and grading for SLM quality regression checks."""

from __future__ import annotations

import re


def extract_boxed(text: str) -> str | None:
    """Extract the last balanced \\boxed{...} expression from model output."""
    matches = list(re.finditer(r"\\boxed\s*\{", text))
    if not matches:
        return None
    start = matches[-1].end()
    depth = 1
    for i in range(start, len(text)):
        if text[i] not in "{}" or text[i - 1] == "\\":
            continue
        depth += 1 if text[i] == "{" else -1
        if not depth:
            return text[start:i].strip()
    return None


def grade_math_answer(value: str | None, kind: str, answer: int | str) -> bool | None:
    """Grade choice (1-5 / ①-⑤ / A-E) or integer numeric answers."""
    if kind not in ("choice", "numeric"):
        return None
    s = (value or "").strip()
    s = re.sub(r"^\\(?:text|mathrm|mathbf)\{([^{}]*)\}$", r"\1", s).strip()
    if kind == "choice":
        s = re.sub(r"^(?:option|choice)\s*", "", s, flags=re.I)
        s = s.translate(str.maketrans("①②③④⑤ABCDEabcde", "123451234512345"))
        m = re.fullmatch(r"\(?([1-5])\)?(?:번)?", s)
        return bool(m and int(m[1]) == int(answer))
    return bool(re.fullmatch(r"\+?0*" + re.escape(str(answer)) + r"(?:\.0+)?", s))
