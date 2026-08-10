"""모든 생성 프롬프트에 no-text + 제품 레퍼런스 락을 강제 주입 (멱등)."""
from __future__ import annotations
import copy

NO_TEXT_DIRECTIVE = (
    "no text, no letters, no typography, no captions, "
    "leave clean copy space for later overlay"
)


def _lock_note(ref_names: list[str]) -> str:
    refs = ", ".join(ref_names) if ref_names else "provided product reference"
    return f"product lock: match reference images exactly ({refs})"


def inject(prompts: dict, ref_names: list[str]) -> dict:
    out = copy.deepcopy(prompts)
    lock = _lock_note(ref_names)
    for cut in out.get("cuts", []):
        if cut.get("constraints_applied"):
            continue
        for field in ("keyframe", "motion"):
            base = cut.get(field, "").rstrip()
            cut[field] = f"{base} | {NO_TEXT_DIRECTIVE} | {lock}"
        cut["constraints_applied"] = True
    return out
