"""optimization_record: architecture-agnostic optimization benchmark recorder."""

from .probes import HardwareProbe, ProbeSummary
from .schema import (
    ArtifactRef,
    EngineInfo,
    RunRecord,
    StageTiming,
    TechniqueEntry,
    diagnose_bottlenecks,
    engine_info,
)
from .specs import BUILTIN_MODEL_SPECS, ModelSpec, load_model_spec
from .store import export_catalog_json, query_runs, sync_runs

__all__ = [
    "ArtifactRef",
    "BUILTIN_MODEL_SPECS",
    "EngineInfo",
    "HardwareProbe",
    "ModelSpec",
    "ProbeSummary",
    "RunRecord",
    "StageTiming",
    "TechniqueEntry",
    "diagnose_bottlenecks",
    "engine_info",
    "export_catalog_json",
    "load_model_spec",
    "query_runs",
    "sync_runs",
]
