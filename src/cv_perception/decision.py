"""Target selection and spatial decision logic."""

from collections.abc import Sequence

from .geometry import classify_horizontal_region
from .models import Decision, Region, TrackedObject


def select_target(objects: Sequence[TrackedObject], target_class: str) -> TrackedObject | None:
    """Select the largest matching tracked object, breaking ties by confidence then ID."""
    matches = [obj for obj in objects if obj.class_name.casefold() == target_class.casefold()]
    if not matches:
        return None
    return max(matches, key=lambda obj: (obj.bounding_box.area, obj.confidence, -obj.track_id))


def make_decision(
    objects: Sequence[TrackedObject], target_class: str, frame_width: int
) -> tuple[Decision, TrackedObject | None]:
    """Return a spatial decision and the tracked object that produced it."""
    target = select_target(objects, target_class)
    if target is None:
        return Decision.NO_TARGET, None
    region = classify_horizontal_region(target.centroid[0], frame_width)
    mapping = {
        Region.LEFT: Decision.TARGET_LEFT,
        Region.CENTER: Decision.TARGET_CENTER,
        Region.RIGHT: Decision.TARGET_RIGHT,
    }
    return mapping[region], target
