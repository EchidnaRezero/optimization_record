"""Offline MOSS-Image v2 structured caption validator (zero third-party deps)."""

from __future__ import annotations

import json
import re
from typing import Any

SUMMARY_KEYS = {"cast", "scene", "lighting_effects", "camera", "camera / composition", "style"}
CHAR_KEYS = {"name", "head", "expression", "body", "outfit", "pose"}
TOP_KEYS = {"id", "summary", "characters", "objects", "texts", "masked_regions"}

REFUSAL_RE = re.compile(
    r"\b(?:i (?:cannot|can[’']t|am sorry|am unable)|i['’]m sorry|as an ai|explicit|inappropriate|unable to (?:assist|comply)|i won['’]t)\b|죄송|할 수 없",
    re.I,
)
QUALITY_RE = re.compile(
    r"\b(?:(?:best|high|great|amazing|very high|normal|low|worst)[ _-]+quality|masterpiece|absurdres|highres|lowres|ultra[ _-]?detailed|very aesthetic|(?:4|8)k)\b",
    re.I,
)
FENCE_RE = re.compile(r"\x60{3}(?:json)?\s*(.*?)\x60{3}", re.I | re.S)


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _invalid_constant(value: str) -> None:
    raise ValueError(value)


def validate_caption(raw: str, expected_id: str | None = None) -> dict[str, Any]:
    """Validate structured JSON caption output and detect refusals or tag leakage."""
    issues: list[str] = []
    warnings: list[str] = []
    fence = FENCE_RE.search(raw)
    payload = fence[1] if fence else raw
    refusal = bool(REFUSAL_RE.search(raw))
    if refusal:
        issues.append("refusal")
    try:
        obj = json.loads(payload, parse_constant=_invalid_constant)
        parsed = True
    except (ValueError, RecursionError):
        parsed, obj = False, None
        issues.append("invalid_json")

    serialized = json.dumps(obj, ensure_ascii=False) if parsed else payload
    if QUALITY_RE.search(serialized):
        issues.append("quality_tag")
    if "::" in serialized:
        issues.append("weight_syntax")

    def _fields(item: Any, keys: set[str], label: str) -> dict[str, Any]:
        if not isinstance(item, dict) or not item:
            issues.append(label + ".structure")
            return {}
        for k, v in item.items():
            if k not in keys or not _nonempty(v):
                issues.append(f"{label}.{k}")
        return item

    if parsed and not isinstance(obj, dict):
        issues.append("root.structure")
    elif parsed:
        issues.extend("unknown." + k for k in sorted(obj.keys() - TOP_KEYS))
        if "id" in obj and not _nonempty(obj["id"]):
            issues.append("id")
        if expected_id is not None and obj.get("id") != expected_id:
            issues.append("id.mismatch")
        summary = _fields(obj.get("summary"), SUMMARY_KEYS, "summary")
        cast = str(summary.get("cast", ""))
        chars = obj.get("characters")
        if not isinstance(chars, list):
            issues.append("characters.structure")
            chars = []
        if len(chars) == 1 and cast and not re.search(r"\bsolo\b", cast, re.I):
            issues.append("cast.missing_solo")
        if not chars and cast:
            issues.append("cast.without_character")
        masked = obj.get("masked_regions", [])
        if not isinstance(masked, list) or not all(_nonempty(m) for m in masked):
            issues.append("masked_regions")
            masked = []
        for i, c in enumerate(chars):
            label = f"characters[{i}]"
            char = _fields(c, CHAR_KEYS, label)
            for key in set(masked) & char.keys():
                issues.append(f"{label}.masked.{key}")
            if _nonempty(char.get("name")):
                name = re.split(r"\s+from\s+", char["name"], flags=re.I)[0].strip()
                names = [name] + [s for s in name.split() if len(s) >= 3]
                if any(
                    re.search(r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])", str(v), re.I)
                    for v in summary.values()
                    for s in names
                    if s
                ):
                    warnings.append(label + ".name_in_summary")
        for group, keys in [("objects", {"role", "caption"}), ("texts", {"text", "caption"})]:
            entries = obj.get(group, [])
            if not isinstance(entries, list):
                issues.append(group + ".structure")
                continue
            for i, entry in enumerate(entries):
                label = f"{group}[{i}]"
                item = _fields(entry, keys, label)
                if item.keys() != keys or (
                    group == "objects"
                    and item.get("role") not in ("held_by_character", "background_prop")
                ):
                    issues.append(label + ".fields")

    violations = issues + warnings
    score = (
        0
        if refusal or not parsed or not isinstance(obj, dict)
        else max(0, 100 - 20 * len(issues) - 10 * len(warnings))
    )
    return {
        "json_ok": parsed,
        "schema_ok": not violations,
        "refusal": refusal,
        "score": score,
        "violations": violations,
        "warnings": warnings,
        "data": obj,
    }
