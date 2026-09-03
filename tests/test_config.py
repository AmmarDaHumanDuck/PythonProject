from pathlib import Path

import pytest

from cv_perception.config import PipelineConfig, parse_source


def test_parse_camera_index() -> None:
    assert parse_source("0") == 0


def test_parse_existing_video_path(tmp_path: Path) -> None:
    video = tmp_path / "video.mp4"
    video.touch()
    assert parse_source(str(video)) == video


@pytest.mark.parametrize("confidence", [-0.01, 1.01])
def test_rejects_invalid_confidence(confidence: float) -> None:
    with pytest.raises(ValueError):
        PipelineConfig(source=0, confidence=confidence)


def test_rejects_missing_video() -> None:
    with pytest.raises(ValueError, match="does not exist"):
        parse_source("missing.mp4")
