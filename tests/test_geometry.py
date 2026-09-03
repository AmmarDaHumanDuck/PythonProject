import pytest

from cv_perception.geometry import classify_horizontal_region
from cv_perception.models import BoundingBox, Region


def test_bounding_box_centroid_and_area() -> None:
    box = BoundingBox(10, 20, 30, 60)
    assert box.centroid == (20.0, 40.0)
    assert box.area == 800


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        (0, Region.LEFT),
        (99, Region.LEFT),
        (100, Region.CENTER),
        (199, Region.CENTER),
        (200, Region.RIGHT),
        (300, Region.RIGHT),
    ],
)
def test_horizontal_regions(x: float, expected: Region) -> None:
    assert classify_horizontal_region(x, 300) is expected


def test_invalid_geometry_input() -> None:
    with pytest.raises(ValueError):
        classify_horizontal_region(0, 0)
    with pytest.raises(ValueError):
        classify_horizontal_region(-1, 300)
