"""Runtime performance measurements."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from statistics import fmean
from time import perf_counter


@dataclass(frozen=True, slots=True)
class MetricSnapshot:
    """Performance values for the current frame."""

    instantaneous_fps: float
    rolling_fps: float
    inference_ms: float


class RuntimeMetrics:
    """Calculate per-frame and rolling performance without including startup time."""

    def __init__(self, window_size: int = 30) -> None:
        if window_size <= 0:
            raise ValueError("window_size must be positive")
        self._durations: deque[float] = deque(maxlen=window_size)
        self._last_time: float | None = None
        self.inference_latencies: list[float] = []

    def update(self, inference_ms: float) -> MetricSnapshot:
        """Record a completed frame and return current metrics."""
        now = perf_counter()
        duration = 0.0 if self._last_time is None else now - self._last_time
        self._last_time = now
        if duration > 0:
            self._durations.append(duration)
        self.inference_latencies.append(inference_ms)
        instantaneous = 1.0 / duration if duration > 0 else 0.0
        rolling = 1.0 / fmean(self._durations) if self._durations else 0.0
        return MetricSnapshot(instantaneous, rolling, inference_ms)

    @property
    def mean_inference_ms(self) -> float:
        """Return mean reported model inference latency."""
        return fmean(self.inference_latencies) if self.inference_latencies else 0.0
