"""Out-of-process hardware probe (wall time, RAM, NVML VRAM/utilization/PCIe/power)."""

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
    mem_utilization_pct: float | None = None
    pcie_rx_mbs: float | None = None
    pcie_tx_mbs: float | None = None
    power_w: float | None = None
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
        self._gpu_util_samples: list[float] = []
        self._mem_util_samples: list[float] = []
        self._pcie_rx_samples: list[float] = []
        self._pcie_tx_samples: list[float] = []
        self._power_samples: list[float] = []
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
                    try:
                        mem = pynvml.nvmlDeviceGetMemoryInfo(handle)
                        vram_mib = mem.used / (1024 * 1024)
                        self._peak_vram_mib = max(self._peak_vram_mib or 0.0, vram_mib)
                    except Exception:
                        pass
                    try:
                        util = pynvml.nvmlDeviceGetUtilizationRates(handle)
                        self._gpu_util_samples.append(float(util.gpu))
                        self._mem_util_samples.append(float(util.memory))
                    except Exception:
                        pass
                    try:
                        rx_kbs = pynvml.nvmlDeviceGetPcieThroughput(
                            handle, pynvml.NVML_PCIE_UTIL_RX_BYTES
                        )
                        tx_kbs = pynvml.nvmlDeviceGetPcieThroughput(
                            handle, pynvml.NVML_PCIE_UTIL_TX_BYTES
                        )
                        self._pcie_rx_samples.append(float(rx_kbs) / 1024.0)
                        self._pcie_tx_samples.append(float(tx_kbs) / 1024.0)
                    except Exception:
                        pass
                    try:
                        power_mw = pynvml.nvmlDeviceGetPowerUsage(handle)
                        self._power_samples.append(float(power_mw) / 1000.0)
                    except Exception:
                        pass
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

    @staticmethod
    def _avg(values: list[float]) -> float | None:
        return round(sum(values) / len(values), 2) if values else None

    def __exit__(self, exc_type, exc, tb) -> None:
        elapsed_ms = (time.perf_counter_ns() - self._start_ns) / 1_000_000.0
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=2.0)
        self.summary = ProbeSummary(
            wall_time_ms=round(elapsed_ms, 3),
            peak_gpu_memory_mib=round(self._peak_vram_mib, 2) if self._peak_vram_mib is not None else None,
            peak_cpu_memory_mib=round(self._peak_ram_mib, 2) if self._peak_ram_mib is not None else None,
            gpu_utilization_pct=self._avg(self._gpu_util_samples),
            mem_utilization_pct=self._avg(self._mem_util_samples),
            pcie_rx_mbs=self._avg(self._pcie_rx_samples),
            pcie_tx_mbs=self._avg(self._pcie_tx_samples),
            power_w=self._avg(self._power_samples),
            samples=self._sample_count,
        )


class StageRecorder:
    """Record per-stage wall time (ms), peak VRAM (GiB), and peak RAM (GiB) for run.json."""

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
            ram_gib = (
                round(s.peak_cpu_memory_mib / 1024.0, 2)
                if s.peak_cpu_memory_mib is not None
                else None
            )
            self._recorder.stages[self._name] = {
                "ms": round(s.wall_time_ms, 1),
                "peak_vram_gib": vram_gib,
                "peak_ram_gib": ram_gib,
            }
