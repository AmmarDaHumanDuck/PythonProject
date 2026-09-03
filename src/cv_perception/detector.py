"""Ultralytics YOLO detector and tracker adapter."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .models import BoundingBox, TrackedObject


class YoloTracker:
    """Run YOLO inference with Ultralytics' persistent multi-object tracking."""

    def __init__(self, model_name: str, confidence: float, tracker: str) -> None:
        try:
            from ultralytics import YOLO
        except ImportError as exc:
            raise RuntimeError(
                "Ultralytics is not installed; run `pip install -r requirements.txt`"
            ) from exc
        try:
            self._model = YOLO(model_name)
        except Exception as exc:
            raise RuntimeError(f"unable to load YOLO model {model_name!r}: {exc}") from exc
        self._confidence = confidence
        self._tracker = tracker

    def track(self, frame: Any) -> tuple[list[TrackedObject], float]:
        """Track objects in one frame and return objects plus inference milliseconds."""
        try:
            result = self._model.track(
                frame, persist=True, conf=self._confidence, tracker=self._tracker, verbose=False
            )[0]
        except Exception as exc:
            raise RuntimeError(f"YOLO tracking failed: {exc}") from exc
        speed: Mapping[str, float] = result.speed or {}
        latency_ms = float(speed.get("inference", 0.0))
        boxes = result.boxes
        if boxes is None or boxes.id is None:
            return [], latency_ms

        names = result.names
        xyxy = boxes.xyxy.cpu().tolist()
        confidences = boxes.conf.cpu().tolist()
        class_ids = boxes.cls.int().cpu().tolist()
        track_ids = boxes.id.int().cpu().tolist()
        objects = [
            TrackedObject(
                class_name=str(names[class_id]),
                confidence=float(confidence),
                bounding_box=BoundingBox(*(float(value) for value in coords)),
                track_id=int(track_id),
            )
            for coords, confidence, class_id, track_id in zip(
                xyxy, confidences, class_ids, track_ids, strict=True
            )
        ]
        return objects, latency_ms
