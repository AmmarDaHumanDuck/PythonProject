"""Runtime configuration and input validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class PipelineConfig:
    """Validated settings used to construct a perception pipeline."""

    source: int | Path
    model: str = "yolo11n.pt"
    target_class: str = "person"
    confidence: float = 0.35
    tracker: str = "bytetrack.yaml"
    display: bool = True
    output: Path | None = None
    max_frames: int | None = None

    def __post_init__(self) -> None:
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        if not self.target_class.strip():
            raise ValueError("target_class must not be empty")
        if self.max_frames is not None and self.max_frames <= 0:
            raise ValueError("max_frames must be positive")
        if isinstance(self.source, int) and self.source < 0:
            raise ValueError("camera index must be non-negative")


def parse_source(value: str) -> int | Path:
    """Parse an integer camera index or validate a video path."""
    try:
        camera_index = int(value)
    except ValueError:
        path = Path(value).expanduser()
        if not path.is_file():
            raise ValueError(f"video source does not exist: {path}") from None
        return path
    if camera_index < 0:
        raise ValueError("camera index must be non-negative")
    return camera_index
