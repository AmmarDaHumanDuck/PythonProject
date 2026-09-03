from cv_perception.decision import make_decision, select_target
from cv_perception.models import BoundingBox, Decision, TrackedObject


def obj(
    name: str, confidence: float, box: tuple[float, float, float, float], track_id: int
) -> TrackedObject:
    return TrackedObject(name, confidence, BoundingBox(*box), track_id)


def test_selects_largest_matching_target() -> None:
    objects = [
        obj("car", 0.99, (0, 0, 250, 250), 1),
        obj("person", 0.95, (0, 0, 20, 20), 2),
        obj("person", 0.60, (200, 0, 260, 80), 3),
    ]
    assert select_target(objects, "PERSON") == objects[2]


def test_decision_uses_selected_target_centroid() -> None:
    target = obj("person", 0.8, (220, 0, 280, 100), 7)
    assert make_decision([target], "person", 300) == (Decision.TARGET_RIGHT, target)


def test_no_matching_target() -> None:
    assert make_decision([], "person", 300) == (Decision.NO_TARGET, None)
