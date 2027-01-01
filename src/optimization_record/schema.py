"""Strict JSON schemas and validators for optimization_record."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

LAYERS = ("L1", "L2", "L3", "L4", "L5", "L6")
TASK_KINDS = ("default", "selected")
EXEC_PATTERNS = ("single", "repeat", "micro_train")
SCOPES = ("model", "pipeline")
DIRECTIONS = ("lower_is_better", "higher_is_better")
EXP_KINDS = ("baseline", "challenger")
CHANGE_OPS = ("on", "off", "swap", "tune")
RUN_STATUSES = ("ok", "oom", "error", "timeout")
QUALITY_VERDICTS = ("pass", "degraded", "broken", "unverified")
RUN_OUTCOMES = ("baseline", "promoted", "envelope", "conditional", "rejected", "avoid")
ISSUE_STATUSES = ("resolved", "workaround", "blocked")
ARTIFACT_KINDS = ("image", "video", "audio", "text", "plot", "data")

MAX_SHORT_TEXT = 100
DEFAULT_EXPECTED_FILES = [
    "spec.json",
    "raw/*/run.json",
    "raw/*/snapshot.*",
    "raw/*/artifacts/*",
    "report.md",
]


def _check_short_text(value: str, field_name: str, *, max_len: int = MAX_SHORT_TEXT) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string")
    if "\n" in value or "\r" in value:
        raise ValueError(f"{field_name} must be a single line (no newlines)")
    if len(value) > max_len:
        raise ValueError(f"{field_name} exceeds {max_len} chars ({len(value)})")
    return value


def _check_enum(value: str, allowed: tuple[str, ...], field_name: str) -> str:
    if value not in allowed:
        raise ValueError(f"{field_name} must be one of {allowed}, got {value!r}")
    return value


def _check_non_empty(value: str, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty string")
    return value


def _load_json(path: str | Path) -> dict[str, Any]:
    p = Path(path)
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{p} must contain a JSON object")
    return data


def _save_json(path: str | Path, payload: dict[str, Any]) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return p


@dataclass
class TechniqueImpl:
    runtime: str
    apply: str = ""
    repo: str | None = None
    commit: str | None = None

    def validate(self) -> None:
        _check_non_empty(self.runtime, "impl.runtime")
        _check_short_text(self.apply, "impl.apply", max_len=160)


@dataclass
class TechniqueEntry:
    id: str
    category: str
    requires_sm: list[int] = field(default_factory=list)
    conflicts_with: list[str] = field(default_factory=list)
    impls: list[TechniqueImpl] = field(default_factory=list)
    note: str = ""

    def validate(self) -> None:
        _check_non_empty(self.id, "technique.id")
        _check_non_empty(self.category, "technique.category")
        _check_short_text(self.note, "technique.note")
        for sm in self.requires_sm:
            if not isinstance(sm, int) or sm <= 0:
                raise ValueError(f"requires_sm entries must be positive ints, got {sm!r}")
        for impl in self.impls:
            impl.validate()

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TechniqueEntry":
        impls = [
            impl if isinstance(impl, TechniqueImpl) else TechniqueImpl(**impl)
            for impl in data.get("impls", [])
        ]
        entry = cls(
            id=data["id"],
            category=data["category"],
            requires_sm=list(data.get("requires_sm", [])),
            conflicts_with=list(data.get("conflicts_with", [])),
            impls=impls,
            note=data.get("note", ""),
        )
        entry.validate()
        return entry


@dataclass
class TechniqueLayerFile:
    layer: str
    techniques: list[TechniqueEntry] = field(default_factory=list)

    def validate(self) -> None:
        _check_enum(self.layer, LAYERS, "layer")
        seen: set[str] = set()
        for tech in self.techniques:
            tech.validate()
            if tech.id in seen:
                raise ValueError(f"Duplicate technique id {tech.id!r} in layer {self.layer}")
            seen.add(tech.id)

    def save(self, path: str | Path) -> Path:
        self.validate()
        return _save_json(path, asdict(self))

    @classmethod
    def load(cls, path: str | Path) -> "TechniqueLayerFile":
        data = _load_json(path)
        obj = cls(
            layer=data["layer"],
            techniques=[TechniqueEntry.from_dict(t) for t in data.get("techniques", [])],
        )
        obj.validate()
        return obj


@dataclass
class PrimaryMetricSpec:
    key: str
    direction: str = "lower_is_better"

    def validate(self) -> None:
        _check_non_empty(self.key, "primary_metric.key")
        _check_enum(self.direction, DIRECTIONS, "primary_metric.direction")


@dataclass
class QualCheckSpec:
    required: bool = False
    artifact_kind: str | None = None
    compare_against: str = "baseline"
    tags: list[str] = field(default_factory=list)

    def validate(self) -> None:
        if self.artifact_kind is not None:
            _check_enum(self.artifact_kind, ARTIFACT_KINDS, "qual_check.artifact_kind")


@dataclass
class BenchmarkSpec:
    id: str
    task_kind: str
    exec_pattern: str
    scope: str
    stages: list[str]
    primary_metric: PrimaryMetricSpec
    quant_metrics: list[str] = field(default_factory=list)
    qual_check: QualCheckSpec = field(default_factory=QualCheckSpec)
    inputs: dict[str, Any] = field(default_factory=dict)
    note: str = ""

    def validate(self) -> None:
        _check_non_empty(self.id, "benchmark.id")
        _check_enum(self.task_kind, TASK_KINDS, "benchmark.task_kind")
        _check_enum(self.exec_pattern, EXEC_PATTERNS, "benchmark.exec_pattern")
        _check_enum(self.scope, SCOPES, "benchmark.scope")
        if not self.stages:
            raise ValueError("benchmark.stages must be non-empty")
        for s in self.stages:
            _check_non_empty(s, "benchmark.stages[]")
        self.primary_metric.validate()
        self.qual_check.validate()
        _check_short_text(self.note, "benchmark.note")

    def save(self, path: str | Path) -> Path:
        self.validate()
        return _save_json(path, asdict(self))

    @classmethod
    def load(cls, path: str | Path) -> "BenchmarkSpec":
        data = _load_json(path)
        pm = data["primary_metric"]
        qc = data.get("qual_check", {})
        obj = cls(
            id=data["id"],
            task_kind=data["task_kind"],
            exec_pattern=data["exec_pattern"],
            scope=data["scope"],
            stages=list(data["stages"]),
            primary_metric=pm if isinstance(pm, PrimaryMetricSpec) else PrimaryMetricSpec(**pm),
            quant_metrics=list(data.get("quant_metrics", [])),
            qual_check=qc if isinstance(qc, QualCheckSpec) else QualCheckSpec(**qc),
            inputs=dict(data.get("inputs", {})),
            note=data.get("note", ""),
        )
        obj.validate()
        return obj


@dataclass
class PlannedChange:
    op: str
    layer: str
    technique_id: str

    def validate(self) -> None:
        _check_enum(self.op, CHANGE_OPS, "planned_changes[].op")
        _check_enum(self.layer, LAYERS, "planned_changes[].layer")
        _check_non_empty(self.technique_id, "planned_changes[].technique_id")


@dataclass
class ExperimentSpec:
    exp_id: str
    kind: str
    model_key: str
    model_id: str
    gpu: str
    benchmark_id: str
    date: str = ""
    champion_ref: dict[str, Any] | None = None
    budget: dict[str, Any] = field(default_factory=dict)
    planned_changes: list[PlannedChange] = field(default_factory=list)
    expected_files: list[str] = field(default_factory=lambda: list(DEFAULT_EXPECTED_FILES))
    note: str = ""

    def validate(self) -> None:
        _check_non_empty(self.exp_id, "spec.exp_id")
        _check_enum(self.kind, EXP_KINDS, "spec.kind")
        _check_non_empty(self.model_key, "spec.model_key")
        _check_non_empty(self.model_id, "spec.model_id")
        _check_non_empty(self.gpu, "spec.gpu")
        _check_non_empty(self.benchmark_id, "spec.benchmark_id")
        _check_short_text(self.note, "spec.note")
        for ch in self.planned_changes:
            ch.validate()
        if not self.expected_files:
            raise ValueError("spec.expected_files must be non-empty")

    def save(self, path: str | Path) -> Path:
        self.validate()
        return _save_json(path, asdict(self))

    @classmethod
    def load(cls, path: str | Path) -> "ExperimentSpec":
        data = _load_json(path)
        changes = [
            c if isinstance(c, PlannedChange) else PlannedChange(**c)
            for c in data.get("planned_changes", [])
        ]
        obj = cls(
            exp_id=data["exp_id"],
            kind=data["kind"],
            model_key=data["model_key"],
            model_id=data["model_id"],
            gpu=data["gpu"],
            benchmark_id=data["benchmark_id"],
            date=data.get("date", ""),
            champion_ref=data.get("champion_ref"),
            budget=dict(data.get("budget", {})),
            planned_changes=changes,
            expected_files=list(data.get("expected_files", DEFAULT_EXPECTED_FILES)),
            note=data.get("note", ""),
        )
        obj.validate()
        return obj


@dataclass
class RuntimeInfo:
    name: str
    version: str | None = None
    commit: str | None = None
    repo: str | None = None

    def validate(self) -> None:
        _check_non_empty(self.name, "runtime.name")


@dataclass
class StageSample:
    ms: float
    peak_vram_gib: float | None = None

    def validate(self, stage_name: str) -> None:
        if not isinstance(self.ms, (int, float)) or self.ms < 0:
            raise ValueError(f"stages.{stage_name}.ms must be >= 0")
        if self.peak_vram_gib is not None and (
            not isinstance(self.peak_vram_gib, (int, float)) or self.peak_vram_gib < 0
        ):
            raise ValueError(f"stages.{stage_name}.peak_vram_gib must be >= 0")


@dataclass
class QualityResult:
    verdict: str = "unverified"
    tags: list[str] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)

    def validate(self) -> None:
        _check_enum(self.verdict, QUALITY_VERDICTS, "quality.verdict")
        for t in self.tags:
            _check_short_text(t, "quality.tags[]", max_len=40)


@dataclass
class ArtifactRef:
    label: str
    kind: str
    path: str

    def validate(self) -> None:
        _check_non_empty(self.label, "artifact.label")
        _check_enum(self.kind, ARTIFACT_KINDS, "artifact.kind")
        _check_non_empty(self.path, "artifact.path")
        if Path(self.path).is_absolute():
            raise ValueError(f"artifact.path must be relative, got {self.path!r}")


@dataclass
class RunRecord:
    run_id: str
    model_key: str
    gpu: str
    benchmark_id: str
    runtime: RuntimeInfo
    applied_layers: dict[str, list[str]]
    status: str
    outcome: str
    metrics: dict[str, Any] = field(default_factory=dict)
    stages: dict[str, StageSample] = field(default_factory=dict)
    quality: QualityResult = field(default_factory=QualityResult)
    baseline_run_id: str | None = None
    recipe_file: str | None = None
    options: dict[str, Any] = field(default_factory=dict)
    artifacts: list[ArtifactRef] = field(default_factory=list)
    note: str = ""

    def validate(self) -> None:
        _check_non_empty(self.run_id, "run.run_id")
        _check_non_empty(self.model_key, "run.model_key")
        _check_non_empty(self.gpu, "run.gpu")
        _check_non_empty(self.benchmark_id, "run.benchmark_id")
        self.runtime.validate()
        _check_enum(self.status, RUN_STATUSES, "run.status")
        _check_enum(self.outcome, RUN_OUTCOMES, "run.outcome")
        if not isinstance(self.applied_layers, dict):
            raise ValueError("run.applied_layers must be a dict")
        unknown_layers = set(self.applied_layers.keys()) - set(LAYERS)
        if unknown_layers:
            raise ValueError(f"Unknown layers in applied_layers: {sorted(unknown_layers)}")
        for layer, items in self.applied_layers.items():
            if not isinstance(items, list):
                raise ValueError(f"applied_layers.{layer} must be a list")
            for item in items:
                _check_short_text(item, f"applied_layers.{layer}[]", max_len=60)
        for s_name, sample in self.stages.items():
            _check_non_empty(s_name, "stages key")
            sample.validate(s_name)
        self.quality.validate()
        for art in self.artifacts:
            art.validate()
        if self.recipe_file is not None and Path(self.recipe_file).is_absolute():
            raise ValueError(f"recipe_file must be relative, got {self.recipe_file!r}")
        _check_short_text(self.note, "run.note")

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        # Normalize applied_layers to always have L1..L6 keys in canonical order
        layers_norm = {k: list(self.applied_layers.get(k, [])) for k in LAYERS}
        d = asdict(self)
        d["applied_layers"] = layers_norm
        return d

    def save(self, path: str | Path) -> Path:
        return _save_json(path, self.to_dict())

    @classmethod
    def load(cls, path: str | Path) -> "RunRecord":
        data = _load_json(path)
        rt = data["runtime"]
        q = data.get("quality", {})
        stages_raw = data.get("stages", {})
        stages = {
            k: (v if isinstance(v, StageSample) else StageSample(**v))
            for k, v in stages_raw.items()
        }
        artifacts = [
            a if isinstance(a, ArtifactRef) else ArtifactRef(**a)
            for a in data.get("artifacts", [])
        ]
        obj = cls(
            run_id=data["run_id"],
            model_key=data["model_key"],
            gpu=data["gpu"],
            benchmark_id=data["benchmark_id"],
            runtime=rt if isinstance(rt, RuntimeInfo) else RuntimeInfo(**rt),
            applied_layers={k: list(data.get("applied_layers", {}).get(k, [])) for k in LAYERS},
            status=data["status"],
            outcome=data["outcome"],
            metrics=dict(data.get("metrics", {})),
            stages=stages,
            quality=q if isinstance(q, QualityResult) else QualityResult(**q),
            baseline_run_id=data.get("baseline_run_id"),
            recipe_file=data.get("recipe_file"),
            options=dict(data.get("options", {})),
            artifacts=artifacts,
            note=data.get("note", ""),
        )
        obj.validate()
        return obj


@dataclass
class IssueRecord:
    exp_id: str
    status: str
    category: str
    stage: str
    symptom_tags: list[str]
    cause: str
    resolution: str
    log_paths: list[str] = field(default_factory=list)
    model_key: str | None = None
    date: str = ""

    def validate(self) -> None:
        _check_non_empty(self.exp_id, "issue.exp_id")
        _check_enum(self.status, ISSUE_STATUSES, "issue.status")
        _check_non_empty(self.category, "issue.category")
        _check_non_empty(self.stage, "issue.stage")
        if not self.symptom_tags:
            raise ValueError("issue.symptom_tags must be non-empty")
        for tag in self.symptom_tags:
            _check_short_text(tag, "issue.symptom_tags[]", max_len=40)
        _check_short_text(self.cause, "issue.cause")
        _check_short_text(self.resolution, "issue.resolution")
        for lp in self.log_paths:
            if Path(lp).is_absolute():
                raise ValueError(f"issue.log_paths[] must be relative, got {lp!r}")

    def save(self, path: str | Path) -> Path:
        self.validate()
        return _save_json(path, asdict(self))

    @classmethod
    def load(cls, path: str | Path) -> "IssueRecord":
        data = _load_json(path)
        obj = cls(
            exp_id=data["exp_id"],
            status=data["status"],
            category=data["category"],
            stage=data["stage"],
            symptom_tags=list(data["symptom_tags"]),
            cause=data["cause"],
            resolution=data["resolution"],
            log_paths=list(data.get("log_paths", [])),
            model_key=data.get("model_key"),
            date=data.get("date", ""),
        )
        obj.validate()
        return obj
