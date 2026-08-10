from pathlib import Path
from scripts.check_deps import check_deps


def test_skills_detected_when_present(tmp_path):
    skills = tmp_path / ".claude" / "skills"
    for name in ("tvc-storyboard", "image-director", "video-director"):
        (skills / name).mkdir(parents=True)
        (skills / name / "SKILL.md").write_text("x")
    report = check_deps(home=tmp_path, env={})
    assert report["skills"] == {
        "tvc-storyboard": True,
        "image-director": True,
        "video-director": True,
    }


def test_missing_skill_reported_false(tmp_path):
    report = check_deps(home=tmp_path, env={})
    assert report["skills"]["tvc-storyboard"] is False


def test_higgsfield_hint_from_env(tmp_path):
    assert check_deps(home=tmp_path, env={"TEASER_FACTORY_HIGGSFIELD": "1"})["higgsfield_hint"] is True
    assert check_deps(home=tmp_path, env={})["higgsfield_hint"] is False


def test_remotion_ready_tracks_node(tmp_path, monkeypatch):
    import scripts.check_deps as m
    monkeypatch.setattr(m.shutil, "which", lambda name: "/usr/bin/node" if name == "node" else None)
    report = check_deps(home=tmp_path, env={})
    assert report["node"] is True and report["remotion_ready"] is True
