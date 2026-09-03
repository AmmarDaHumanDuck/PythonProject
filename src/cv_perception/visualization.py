"""OpenCV overlays for tracked objects, decisions, and metrics."""

from __future__ import annotations

from typing import Any

from .metrics import MetricSnapshot
from .models import Decision, TrackedObject


def annotate_frame(
    frame: Any,
    objects: list[TrackedObject],
    decision: Decision,
    metrics: MetricSnapshot,
    selected_track_id: int | None,
) -> Any:
    """Draw pipeline output on a frame in place and return it."""
    import cv2

    height, width = frame.shape[:2]
    for boundary in (width // 3, 2 * width // 3):
        cv2.line(frame, (boundary, 0), (boundary, height), (90, 90, 90), 1)
    for obj in objects:
        box = obj.bounding_box
        color = (0, 220, 255) if obj.track_id == selected_track_id else (70, 220, 70)
        p1, p2 = (int(box.x1), int(box.y1)), (int(box.x2), int(box.y2))
        cv2.rectangle(frame, p1, p2, color, 2)
        cx, cy = (int(value) for value in obj.centroid)
        cv2.circle(frame, (cx, cy), 3, color, -1)
        label = f"{obj.class_name} #{obj.track_id} {obj.confidence:.2f}"
        cv2.putText(
            frame, label, (p1[0], max(18, p1[1] - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2
        )
    lines = (
        decision.value,
        f"FPS {metrics.instantaneous_fps:.1f} | avg {metrics.rolling_fps:.1f}",
        f"inference {metrics.inference_ms:.1f} ms",
    )
    for index, text in enumerate(lines):
        cv2.putText(
            frame, text, (12, 26 + index * 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2
        )
    return frame
