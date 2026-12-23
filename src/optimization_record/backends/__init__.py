"""Backend execution plan primitives (no GPU or server launch on import)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from ..schema import EngineInfo


@dataclass
class ExecutionPlan:
    """Offline execution plan for any inference or training backend."""

    backend_type: str
    gpu: str
    engine: EngineInfo
    argv: list[str] = field(default_factory=list)
    env: dict[str, str] = field(default_factory=dict)
    payload: dict[str, Any] = field(default_factory=dict)
    mode: str = "inference"

    def save_snapshot(self, path: str | Path) -> Path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        body = json.dumps(asdict(self), ensure_ascii=False, indent=2, allow_nan=False)
        target.write_text(body + "\n", encoding="utf-8")
        return target
