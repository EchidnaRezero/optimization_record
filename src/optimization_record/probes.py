"""Out-of-process hardware probe (wall time, RAM, NVML VRAM/utilization)."""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass


@dataclass(frozen=True)
class ProbeSummary:
    wall_time_ms: float
    peak_gpu_memory_mib: float | None = None
    peak_cpu_memory_mib: float | None = None
    gpu_utilization_pct: float | None = None
    samples: int = 0


class HardwareProbe:
    """Backend-agnostic context manager that polls host RAM and NVML if installed."""

    def __init__(self, *, poll_interval_s: float = 0.25, gpu_index: int = 0) -> None:
        if poll_interval_s <= 0:
            raise ValueError("poll_interval_s must be positive")
        self.poll_interval_s = poll_interval_s
        self.gpu_index = gpu_index
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._start_ns: int = 0
        self._peak_vram_mib: float | None = None
        self._peak_ram_mib: float | None = None
        self._util_samples: list[float] = []
        self._sample_count: int = 0
        self.summary: ProbeSummary | None = None

    def _poll_loop(self) -> None:
        psutil = None
        pynvml = None
        handle = None
        try:
            import psutil as _psutil  # type: ignore

            psutil = _psutil
        except ImportError:
            pass
        try:
            import pynvml as _pynvml  # type: ignore

            _pynvml.nvmlInit()
            handle = _pynvml.nvmlDeviceGetHandleByIndex(self.gpu_index)
            pynvml = _pynvml
        except Exception:
            pynvml = None
            handle = None

        try:
            while not self._stop.is_set():
                self._sample_count += 1
                if psutil is not None:
                    used_mib = psutil.virtual_memory().used / (1024 * 1024)
                    self._peak_ram_mib = max(self._peak_ram_mib or 0.0, used_mib)
                if pynvml is not None and handle is not None:
                    mem = pynvml.nvmlDeviceGetMemoryInfo(handle)
                    vram_mib = mem.used / (1024 * 1024)
                    self._peak_vram_mib = max(self._peak_vram_mib or 0.0, vram_mib)
                    util = pynvml.nvmlDeviceGetUtilizationRates(handle)
                    self._util_samples.append(float(util.gpu))
                self._stop.wait(self.poll_interval_s)
        finally:
            if pynvml is not None:
                try:
                    pynvml.nvmlShutdown()
                except Exception:
                    pass

    def __enter__(self) -> "HardwareProbe":
        self._stop.clear()
        self._start_ns = time.perf_counter_ns()
        self._thread = threading.Thread(target=self._poll_loop, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        elapsed_ms = (time.perf_counter_ns() - self._start_ns) / 1_000_000.0
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=2.0)
        avg_util = (
            sum(self._util_samples) / len(self._util_samples)
            if self._util_samples
            else None
        )
        self.summary = ProbeSummary(
            wall_time_ms=round(elapsed_ms, 3),
            peak_gpu_memory_mib=round(self._peak_vram_mib, 2) if self._peak_vram_mib is not None else None,
            peak_cpu_memory_mib=round(self._peak_ram_mib, 2) if self._peak_ram_mib is not None else None,
            gpu_utilization_pct=round(avg_util, 2) if avg_util is not None else None,
            samples=self._sample_count,
        )


class StageRecorder:
    """Record per-stage wall time (ms) and peak VRAM (GiB) directly for run.json."""

    def __init__(self, *, poll_interval_s: float = 0.25, gpu_index: int = 0) -> None:
        self.poll_interval_s = poll_interval_s
        self.gpu_index = gpu_index
        self.stages: dict[str, dict[str, float | None]] = {}

    def stage(self, name: str) -> "_StageContext":
        return _StageContext(self, name)


class _StageContext:
    def __init__(self, recorder: StageRecorder, name: str) -> None:
        self._recorder = recorder
        self._name = name
        self._probe = HardwareProbe(
            poll_interval_s=recorder.poll_interval_s,
            gpu_index=recorder.gpu_index,
        )

    def __enter__(self) -> "_StageContext":
        self._probe.__enter__()
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self._probe.__exit__(exc_type, exc, tb)
        s = self._probe.summary
        if s is not None:
            vram_gib = (
                round(s.peak_gpu_memory_mib / 1024.0, 2)
                if s.peak_gpu_memory_mib is not None
                else None
            )
            self._recorder.stages[self._name] = {
                "ms": round(s.wall_time_ms, 1),
                "peak_vram_gib": vram_gib,
            }

