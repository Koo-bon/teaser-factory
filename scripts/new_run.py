"""새 티저 run 폴더를 스캐폴딩한다."""
from __future__ import annotations
import shutil
from pathlib import Path

import yaml


def new_run(run_name: str, refs: list[Path], base_dir: Path) -> Path:
    base_dir = Path(base_dir)
    run = base_dir / "runs" / run_name
    if run.exists():
        raise FileExistsError(f"run already exists: {run}")
    (run / "refs").mkdir(parents=True)
    (run / "clips").mkdir()
    template = base_dir / "runs" / "_template" / "brief.yaml"
    shutil.copyfile(template, run / "brief.yaml")
    for ref in refs:
        shutil.copyfile(ref, run / "refs" / Path(ref).name)

    brief_path = run / "brief.yaml"
    data = yaml.safe_load(brief_path.read_text()) or {}
    data["refs"] = sorted(p.name for p in (run / "refs").iterdir())
    brief_path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False))

    return run
