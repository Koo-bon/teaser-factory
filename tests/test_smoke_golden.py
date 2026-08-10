"""넘어짐감지 제품으로 코어 경로 스모크: run 생성 → 제약 주입까지."""
from pathlib import Path
from scripts.new_run import new_run
from scripts.inject_constraints import inject, NO_TEXT_DIRECTIVE

BASE = Path(__file__).resolve().parents[1]  # teaser-factory/


def test_core_pipeline_smoke(tmp_path):
    # _template 준비 (실제 템플릿 복사)
    tpl = tmp_path / "runs" / "_template"; tpl.mkdir(parents=True)
    (tpl / "brief.yaml").write_text((BASE / "runs" / "_template" / "brief.yaml").read_text())
    ref = tmp_path / "hero.png"; ref.write_bytes(b"fake-product-photo")

    run = new_run("fall-detect-smoke", [ref], base_dir=tmp_path)
    assert (run / "refs" / "hero.png").exists()

    storyboard_like = {"cuts": [
        {"id": 1, "keyframe": "sensor on floor", "motion": "push in"},
        {"id": 2, "keyframe": "elderly person walking", "motion": "follow"},
    ]}
    prompts = inject(storyboard_like, ["hero.png"])
    assert all(NO_TEXT_DIRECTIVE in c["keyframe"] for c in prompts["cuts"])
    assert all("hero.png" in c["motion"] for c in prompts["cuts"])
