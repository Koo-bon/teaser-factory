"""run 데이터를 remotion props(overlay.json)로 조립·검증한다."""
from __future__ import annotations

# remotion 폴백용 카메라 무빙 프리셋 (schema.ts의 MOTION_PRESETS와 반드시 일치).
# 전체 카탈로그·프롬프트 매핑은 references/camera-moves.md 참조.
MOTION_PRESETS = (
    "zoom_in",
    "zoom_out",
    "push_in",
    "pan_right",
    "pan_left",
    "tilt_up",
    "static",
)
DEFAULT_MOTION = "zoom_in"


def build_overlay(scenes: list[dict], fps: int = 30, width: int = 1080, height: int = 1920) -> dict:
    if not scenes:
        raise ValueError("at least one scene required")
    norm = []
    prev_end = None
    for i, s in enumerate(scenes):
        src = str(s.get("src", "")).strip()
        if not src:
            raise ValueError(f"scene {i}: src required")
        start, end = float(s["start"]), float(s["end"])
        if end <= start:
            raise ValueError(f"scene {i}: end must be > start")
        if prev_end is not None and start < prev_end:
            raise ValueError(f"scene {i}: overlaps previous scene (start {start} < prev end {prev_end})")
        motion = s.get("motion", DEFAULT_MOTION)
        if motion not in MOTION_PRESETS:
            raise ValueError(f"scene {i}: unknown motion '{motion}' (allowed: {', '.join(MOTION_PRESETS)})")
        prev_end = end
        norm.append(
            {
                "src": src,
                "start": start,
                "end": end,
                "caption": str(s.get("caption", "")),
                "motion": motion,
            }
        )
    return {"fps": fps, "width": width, "height": height, "scenes": norm}
