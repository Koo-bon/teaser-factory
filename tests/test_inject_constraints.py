import copy
from scripts.inject_constraints import inject, NO_TEXT_DIRECTIVE


def _prompts():
    return {"cuts": [
        {"id": 1, "keyframe": "close up of sensor on floor", "motion": "slow push in"},
        {"id": 2, "keyframe": "person walking", "motion": "handheld follow"},
    ]}


def test_notext_and_lock_injected_into_every_cut():
    out = inject(_prompts(), ["hero.png"])
    for cut in out["cuts"]:
        assert NO_TEXT_DIRECTIVE in cut["keyframe"]
        assert NO_TEXT_DIRECTIVE in cut["motion"]
        assert "hero.png" in cut["keyframe"]
        assert cut["constraints_applied"] is True


def test_idempotent_no_double_injection():
    once = inject(_prompts(), ["hero.png"])
    twice = inject(once, ["hero.png"])
    for cut in twice["cuts"]:
        assert cut["keyframe"].count(NO_TEXT_DIRECTIVE) == 1


def test_does_not_mutate_input():
    src = _prompts()
    snapshot = copy.deepcopy(src)
    inject(src, ["hero.png"])
    assert src == snapshot
