"""End-to-end perception pipeline orchestration."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from statistics import fmean
from time import perf_counter
from typing import Any

from .capture import VideoSource
from .config import PipelineConfig
from .decision import make_decision
from .detector import YoloTracker
from .metrics import RuntimeMetrics
from .visualization import annotate_frame

LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class RunSummary:
    """Aggregate values returned when a pipeline run finishes."""

    frames_processed: int
    mean_inference_ms: float
    approximate_fps: float


class PerceptionPipeline:
    """Coordinate capture, tracking, decision-making, display, and recording."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config

    def run(self) -> RunSummary:
        """Process frames until EOF, a configured limit, or the user presses q/Escape."""
        import cv2

        detector = YoloTracker(self.config.model, self.config.confidence, self.config.tracker)
        metrics = RuntimeMetrics()
        writer: Any | None = None
        frame_count = 0
        frame_times: list[float] = []
        try:
            with VideoSource(self.config.source) as source:
                width, height = source.size
                if width <= 0 or height <= 0:
                    raise RuntimeError("video source reported invalid dimensions")
                if self.config.output is not None:
                    self.config.output.parent.mkdir(parents=True, exist_ok=True)
                    output_fps = source.fps if source.fps > 0 else 30.0
                    writer = cv2.VideoWriter(
                        str(self.config.output),
                        cv2.VideoWriter_fourcc(*"mp4v"),
                        output_fps,
                        (width, height),
                    )
                    if not writer.isOpened():
                        raise RuntimeError(f"unable to create output video: {self.config.output}")
                while self.config.max_frames is None or frame_count < self.config.max_frames:
                    frame_started = perf_counter()
                    frame = source.read()
                    if frame is None:
                        break
                    objects, inference_ms = detector.track(frame)
                    decision, target = make_decision(objects, self.config.target_class, width)
                    snapshot = metrics.update(inference_ms)
                    annotated = annotate_frame(
                        frame, objects, decision, snapshot, target.track_id if target else None
                    )
                    if writer is not None:
                        writer.write(annotated)
                    if self.config.display:
                        cv2.imshow("CV Perception Pipeline", annotated)
                        key = cv2.waitKey(1) & 0xFF
                        if key in (ord("q"), 27):
                            break
                    frame_count += 1
                    frame_times.append(perf_counter() - frame_started)
        finally:
            if writer is not None:
                writer.release()
            if self.config.display:
                cv2.destroyAllWindows()
        approximate_fps = 1.0 / fmean(frame_times) if frame_times else 0.0
        summary = RunSummary(frame_count, metrics.mean_inference_ms, approximate_fps)
        LOGGER.info(
            "processed=%d mean_inference_ms=%.2f approximate_fps=%.2f",
            summary.frames_processed,
            summary.mean_inference_ms,
            summary.approximate_fps,
        )
        return summary
