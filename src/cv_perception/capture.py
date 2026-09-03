"""OpenCV video capture abstraction."""

from __future__ import annotations

from pathlib import Path
from typing import Any


class VideoSource:
    """Context-managed webcam or file-backed frame source."""

    def __init__(self, source: int | Path) -> None:
        import cv2

        self._cv2 = cv2
        self._capture = cv2.VideoCapture(str(source) if isinstance(source, Path) else source)
        if not self._capture.isOpened():
            self._capture.release()
            raise RuntimeError(f"unable to open video source: {source}")

    @property
    def fps(self) -> float:
        """Return declared source FPS, or zero when unavailable."""
        return float(self._capture.get(self._cv2.CAP_PROP_FPS))

    @property
    def size(self) -> tuple[int, int]:
        """Return source dimensions as ``(width, height)``."""
        return (
            int(self._capture.get(self._cv2.CAP_PROP_FRAME_WIDTH)),
            int(self._capture.get(self._cv2.CAP_PROP_FRAME_HEIGHT)),
        )

    def read(self) -> Any | None:
        """Read the next frame, returning ``None`` at end of stream."""
        ok, frame = self._capture.read()
        return frame if ok else None

    def close(self) -> None:
        """Release the underlying capture device."""
        self._capture.release()

    def __enter__(self) -> VideoSource:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
