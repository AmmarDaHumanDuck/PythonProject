"""Shared domain models for the perception pipeline."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Region(str, Enum):
    """Horizontal thirds of an image."""

    LEFT = "left"
    CENTER = "center"
    RIGHT = "right"


class Decision(str, Enum):
    """Stable output contract for downstream consumers."""

    TARGET_LEFT = "TARGET_LEFT"
    TARGET_CENTER = "TARGET_CENTER"
    TARGET_RIGHT = "TARGET_RIGHT"
    NO_TARGET = "NO_TARGET"


@dataclass(frozen=True, slots=True)
class BoundingBox:
    """Axis-aligned pixel bounding box."""

    x1: float
    y1: float
    x2: float
    y2: float

    @property
    def centroid(self) -> tuple[float, float]:
        """Return the box centre in pixel coordinates."""
        return ((self.x1 + self.x2) / 2.0, (self.y1 + self.y2) / 2.0)

    @property
    def area(self) -> float:
        """Return non-negative box area in square pixels."""
        return max(0.0, self.x2 - self.x1) * max(0.0, self.y2 - self.y1)


@dataclass(frozen=True, slots=True)
class TrackedObject:
    """One tracked detection exposed by the pipeline."""

    class_name: str
    confidence: float
    bounding_box: BoundingBox
    track_id: int

    @property
    def centroid(self) -> tuple[float, float]:
        """Return the object's bounding-box centroid."""
        return self.bounding_box.centroid
