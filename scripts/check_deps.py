"""시작 시 실행: 어떤 생성 경로(힉스필드/remotion)로 갈지 판별하는 의존성 체크."""
from __future__ import annotations
import os
import shutil
from pathlib import Path

SKILL_NAMES = ("tvc-storyboard", "image-director", "video-director")


def check_deps(home: Path | None = None, env: dict | None = None) -> dict:
    home = Path(home) if home is not None else Path.home()
    env = os.environ if env is None else env
    node = shutil.which("node") is not None
    skills = {
        name: (home / ".claude" / "skills" / name / "SKILL.md").exists()
        for name in SKILL_NAMES
    }
    return {
        "node": node,
        "remotion_ready": node,
        "skills": skills,
        "higgsfield_hint": env.get("TEASER_FACTORY_HIGGSFIELD") == "1",
    }
