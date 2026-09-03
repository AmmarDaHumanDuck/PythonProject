"""Deterministic image geometry helpers."""

from .models import Region


def classify_horizontal_region(x: float, frame_width: int) -> Region:
    """Classify an x-coordinate into equal left, centre, or right thirds."""
    if frame_width <= 0:
        raise ValueError("frame_width must be positive")
    if not 0 <= x <= frame_width:
        raise ValueError("x must lie within the frame")
    third = frame_width / 3.0
    if x < third:
        return Region.LEFT
    if x < 2.0 * third:
        return Region.CENTER
    return Region.RIGHT
