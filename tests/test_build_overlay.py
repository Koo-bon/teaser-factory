import pytest
from scripts.build_overlay import build_overlay


def _scenes():
    return [
        {"src": "refs/a.png", "start": 0.0, "end": 3.0, "caption": "넘어짐, 3초 안에 압니다"},
        {"src": "refs/b.png", "start": 3.0, "end": 6.0, "caption": "혼자 계셔도 안심"},
    ]


def test_builds_props_with_defaults():
    out = build_overlay(_scenes())
    assert out["fps"] == 30 and out["width"] == 1080 and out["height"] == 1920
    assert len(out["scenes"]) == 2
    assert out["scenes"][0]["caption"] == "넘어짐, 3초 안에 압니다"


def test_missing_caption_defaults_empty():
    out = build_overlay([{"src": "refs/a.png", "start": 0.0, "end": 2.0}])
    assert out["scenes"][0]["caption"] == ""


def test_end_before_start_raises():
    with pytest.raises(ValueError):
        build_overlay([{"src": "x", "start": 2.0, "end": 1.0}])


def test_overlapping_scenes_raise():
    bad = [
        {"src": "a", "start": 0.0, "end": 3.0},
        {"src": "b", "start": 2.0, "end": 5.0},
    ]
    with pytest.raises(ValueError):
        build_overlay(bad)


def test_empty_scenes_raise():
    with pytest.raises(ValueError):
        build_overlay([])


def test_motion_defaults_to_zoom_in():
    out = build_overlay([{"src": "refs/a.png", "start": 0.0, "end": 2.0}])
    assert out["scenes"][0]["motion"] == "zoom_in"


def test_valid_motion_preserved():
    out = build_overlay([{"src": "refs/a.png", "start": 0.0, "end": 2.0, "motion": "push_in"}])
    assert out["scenes"][0]["motion"] == "push_in"


def test_unknown_motion_raises():
    with pytest.raises(ValueError):
        build_overlay([{"src": "refs/a.png", "start": 0.0, "end": 2.0, "motion": "barrel_roll"}])
