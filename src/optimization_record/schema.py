"""Core architecture-agnostic measurement schema without GPU imports."""

from __future__ import annotations

import json
import re
import sys
from dataclasses import asdict, dataclass, field
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any

TECHNIQUE_CATEGORIES = frozenset({
    "quantization",
    "attention_kernel",
    "caching_or_skip",
    "offload",
    "compilation",
    "parallelism",
    "custom_kernel",
    "other",
})

MODES = frozenset({"inference", "train"})
BACKEND_TYPES = frozenset({"http_server", "comfyui", "cli_runner", "inprocess_python"})
RECORD_LEVELS = frozenset({"verified_run", "analyzed", "unverified_ref"})
RUN_STATUSES = frozenset({"ok", "oom", "error", "blocked"})
_DERIVED_RECORD_KEYS = ("active_ms", "inference_ms", "platform_overhead_ms")
ARTIFACT_KINDS = frozenset({"image", "audio", "heatmap", "text", "video", "plot", "data"})
EXECUTION_SCOPES = frozenset({"standalone", "pipeline"})


@dataclass(frozen=True)
class EngineInfo:
    name: str
    version: str | None = None
    commit: str | None = None
    torch_version: str | None = None
    cuda_version: str | None = None
    triton_version: str | None = None
    transformers_version: str | None = None
    repo_url: str | None = None
    dirty: bool | None = None


def _version(package: str) -> str | None:
    try:
        return version(package)
    except PackageNotFoundError:
        return None


def engine_info(
    name: str,
    *,
    commit: str | None = None,
    repo_url: str | None = None,
    dirty: bool | None = None,
) -> EngineInfo:
    """Inspect the current environment without importing GPU libraries."""
    torch = sys.modules.get("torch")
    build = getattr(torch, "version", None)
    pt = getattr(torch, "__version__", None) or _version("torch")
    if name == "pytorch":
        release = pt
        commit = commit or getattr(build, "git_version", None)
    else:
        release = _version(name)
    match = re.search(r"[+. ]g([0-9a-f]{7,40})\b", release or "")
    return EngineInfo(
        name=name,
        version=release,
        commit=commit or (match[1] if match else None),
        torch_version=pt,
        cuda_version=getattr(build, "cuda", None),
        triton_version=_version("triton"),
        transformers_version=_version("transformers"),
        repo_url=repo_url,
        dirty=dirty,
    )


@dataclass(frozen=True)
class TechniqueEntry:
    """One optimization technique in a stack (free-form name + stable category)."""

    category: str
    name: str
    implementation: dict[str, Any] = field(default_factory=dict)
    params: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.category not in TECHNIQUE_CATEGORIES:
            raise ValueError(f"Unknown technique category: {self.category}")
        if not self.name.strip():
            raise ValueError("Technique name must be non-empty")


@dataclass(frozen=True)
class ArtifactRef:
    """Relative reference to a captured quality/analysis artifact under raw/."""

    kind: str
    label: str
    path: str
    group: str = "quality"

    def __post_init__(self) -> None:
        if self.kind not in ARTIFACT_KINDS:
            raise ValueError(f"Unknown artifact kind: {self.kind}")
        if not self.label.strip() or not self.path.strip():
            raise ValueError("Artifact label and path must be non-empty")
        if Path(self.path).is_absolute() or self.path.startswith(("/", "\\")):
            raise ValueError("Artifact path must be relative to the run directory")


@dataclass(frozen=True)
class StageTiming:
    """Timing and memory breakdown for one stage inside a pipeline run."""

    name: str
    component: str = ""
    elapsed_ms: float = 0.0
    peak_gpu_memory_mib: float | None = None
    notes: str | None = None

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Stage name must be non-empty")
        if self.elapsed_ms < 0:
            raise ValueError("Stage elapsed_ms must be >= 0")


@dataclass
class RunRecord:
    """One inference or training measurement record, with explicit units."""

    model_id: str
    engine: EngineInfo
    gpu: str
    latency_ms: float
    architecture_family: str = "slm"
    mode: str = "inference"
    backend_type: str = "http_server"
    record_level: str = "verified_run"
    status: str = "ok"
    execution_scope: str = "standalone"
    run_id: str | None = None
    baseline_run_id: str | None = None
    techniques: list[TechniqueEntry] = field(default_factory=list)
    options: dict[str, Any] = field(default_factory=dict)
    metrics: dict[str, Any] = field(default_factory=dict)
    quality: dict[str, Any] = field(default_factory=dict)
    artifacts: list[ArtifactRef] = field(default_factory=list)
    stages: list[StageTiming] = field(default_factory=list)
    batch_size: int = 1
    input_tokens: int = 0
    output_tokens: int = 0
    reasoning_tokens: int | None = None
    finish_reason: str | None = None
    peak_gpu_memory_mib: float | None = None
    peak_cpu_memory_mib: float | None = None
    gpu_utilization_pct: float | None = None
    cold_start_ms: float = 0.0
    error_message: str | None = None

    def __post_init__(self) -> None:
        if self.mode not in MODES:
            raise ValueError(f"Invalid mode: {self.mode}")
        if self.backend_type not in BACKEND_TYPES:
            raise ValueError(f"Invalid backend_type: {self.backend_type}")
        if self.record_level not in RECORD_LEVELS:
            raise ValueError(f"Invalid record_level: {self.record_level}")
        if self.status not in RUN_STATUSES:
            raise ValueError(f"Invalid status: {self.status}")
        if self.execution_scope not in EXECUTION_SCOPES:
            raise ValueError(f"Invalid execution_scope: {self.execution_scope}")
        if self.batch_size < 1 or min(self.input_tokens, self.output_tokens) < 0:
            raise ValueError("Invalid batch size or token count")
        if self.reasoning_tokens is not None and not 0 <= self.reasoning_tokens <= self.output_tokens:
            raise ValueError("reasoning_tokens must be within output_tokens")
        if self.latency_ms < 0 or not 0 <= self.cold_start_ms <= self.latency_ms:
            raise ValueError("cold_start_ms must be within latency_ms")
        if self.gpu_utilization_pct is not None and not 0 <= self.gpu_utilization_pct <= 100:
            raise ValueError("Invalid GPU utilization")

    @property
    def inference_ms(self) -> float:
        return self.latency_ms - self.cold_start_ms

    @property
    def active_ms(self) -> float:
        """Elapsed time excluding cold start (applies to both inference and training)."""
        return self.latency_ms - self.cold_start_ms

    @property
    def platform_overhead_ms(self) -> float | None:
        if not self.stages:
            return None
        return round(max(0.0, self.active_ms - sum(s.elapsed_ms for s in self.stages)), 3)

    def save(self, path: str | Path) -> Path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(asdict(self), ensure_ascii=False, indent=2, allow_nan=False)
        target.write_text(payload + "\n", encoding="utf-8")
        return target

    @classmethod
    def load(cls, path: str | Path) -> "RunRecord":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        for key in _DERIVED_RECORD_KEYS:
            data.pop(key, None)
        data["engine"] = EngineInfo(**data["engine"])
        data["techniques"] = [TechniqueEntry(**t) for t in data.get("techniques", [])]
        data["artifacts"] = [ArtifactRef(**a) for a in data.get("artifacts", [])]
        data["stages"] = [StageTiming(**s) for s in data.get("stages", [])]
        return cls(**data)


def diagnose_bottlenecks(
    run: RunRecord,
    *,
    idle_below_pct: float = 50.0,
    reasoning_threshold: float = 0.8,
) -> list[str]:
    """Heuristic bottleneck findings across inference and training runs."""
    findings: list[str] = []
    if run.status == "oom":
        findings.append("oom")
    elif run.status == "error":
        findings.append("runtime_error")
    if run.cold_start_ms > 0:
        findings.append("cold_start")
    if run.batch_size == 1 and run.active_ms > 0:
        if run.gpu_utilization_pct is None:
            if run.architecture_family != "dit":
                findings.append("batch_one_idle_risk")
        elif run.gpu_utilization_pct < idle_below_pct:
            findings.append("batch_one_idle")
    if (
        run.output_tokens
        and run.reasoning_tokens is not None
        and run.reasoning_tokens / run.output_tokens >= reasoning_threshold
    ):
        findings.append("high_reasoning_ratio")
    if run.finish_reason == "length":
        findings.append("length_truncation")
    return findings
