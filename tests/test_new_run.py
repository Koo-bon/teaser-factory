from pathlib import Path
import pytest
import yaml
from scripts.new_run import new_run


def _make_refs(tmp_path):
    a = tmp_path / "a.png"; a.write_bytes(b"img-a")
    b = tmp_path / "b.png"; b.write_bytes(b"img-b")
    return [a, b]


def test_creates_structure_and_copies_refs(tmp_path):
    # _template/brief.yaml 준비
    tpl = tmp_path / "runs" / "_template"; tpl.mkdir(parents=True)
    (tpl / "brief.yaml").write_text("product: \"\"\nrefs: []\n")
    refs = _make_refs(tmp_path)

    run = new_run("teaser-001", refs, base_dir=tmp_path)

    assert run == tmp_path / "runs" / "teaser-001"
    assert (run / "refs" / "a.png").read_bytes() == b"img-a"
    assert (run / "refs" / "b.png").read_bytes() == b"img-b"
    assert (run / "clips").is_dir()
    assert (run / "brief.yaml").exists()


def test_populates_brief_refs(tmp_path):
    tpl = tmp_path / "runs" / "_template"; tpl.mkdir(parents=True)
    (tpl / "brief.yaml").write_text("product: \"\"\nrefs: []\n")
    refs = _make_refs(tmp_path)

    run = new_run("teaser-001", refs, base_dir=tmp_path)

    data = yaml.safe_load((run / "brief.yaml").read_text())
    assert data["refs"] == ["a.png", "b.png"]


def test_duplicate_run_raises(tmp_path):
    tpl = tmp_path / "runs" / "_template"; tpl.mkdir(parents=True)
    (tpl / "brief.yaml").write_text("product: \"\"\n")
    new_run("dup", [], base_dir=tmp_path)
    with pytest.raises(FileExistsError):
        new_run("dup", [], base_dir=tmp_path)
