"""Check the actual published catalogue, its folder routing and the Blender inputs."""
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import unquote

import yaml
from PIL import Image
import pytest

from action_generate_readmes import START, END, generate
from working_navigation import discovery, natural
import working_workshop as workshop

ROOT = Path(__file__).resolve().parents[1]


def test_discovery_and_sort():
    with TemporaryDirectory() as tmp:
        base = Path(tmp)/"navigation_oobb"
        base.mkdir()
        assert discovery(base) == base
        leaf = base/"family"/"1"
        leaf.mkdir(parents=True)
        (leaf/"oomp_id.txt").write_text("demo\n")
        assert discovery(base) == Path(tmp)/"parts/demo"
        (leaf.parent/"2").mkdir()
        assert discovery(base) == leaf.parent
    assert sorted(["10", "9d25", "9d2", "2"], key=natural) == ["2", "9d2", "9d25", "10"]


def test_reject_bad_block_before_writing(tmp_path):
    for name in ("a","b"):
        for base in ("config/part_details", "parts"):
            d = tmp_path/base/name
            d.mkdir(parents=True)
            (d/"working.yaml").write_text("title: Example")
    for malformed in [START, END, END+START, START+END+START]:
        (d/"README_AI.md").write_text(malformed)
        with pytest.raises(ValueError, match="markers"):
            generate(tmp_path)
        assert not (tmp_path/"parts/a/README.md").exists()


def test_published_navigation():
    nav = ROOT/"navigation_oobb"
    assert f"]({discovery(nav).relative_to(ROOT).as_posix()}/)" in (ROOT/"README.md").read_text(encoding="utf8")
    ids = {p.parent.name for p in (ROOT/"config/part_details").glob("*/working.yaml")}
    records = list(nav.rglob("oomp_id.txt"))
    assert {p.read_text().strip() for p in records} == ids
    assert len(records) == len(ids)
    for record in records:
        leaf = record.parent
        folder = ROOT/"parts"/record.read_text().strip()
        assert {p.name for p in leaf.iterdir()} == {"README.md","oomp_id.txt","3dpr.stl"}
        assert (folder/"3dpr.stl").read_bytes() == (leaf/"3dpr.stl").read_bytes()
        links = re.findall(r"\]\(([^)]+)\)", (leaf.parent/"README.md").read_text(encoding="utf8"))
        assert folder in [(leaf.parent/path).resolve() for path in links if path.endswith("/")]
        for page in [folder/"README.md", leaf/"README.md"]:
            text = page.read_text(encoding="utf8")
            assert (folder/"working.yaml").read_text(encoding="utf8").strip() in text
        for page in [folder/"README_AI.md",folder/"part_1/README_AI.md"]:
            assert page.is_file()


def test_published_links():
    pages = [ROOT/"README.md", ROOT/"README_AI.md", ROOT/"output/main/README.md", ROOT/"presentation/README.md"]
    for base in ["parts","navigation_oobb"]:
        pages.extend((ROOT/base).rglob("README*.md"))
    for page in pages:
        text = re.sub(r"```.*?```", "", page.read_text(encoding="utf8"), flags=re.S)
        for link in re.findall(r'(?:\]\(|src=")([^)"]+)', text):
            if link.startswith(("http:", "https:", "#")):
                continue
            target = (page.parent/unquote(link.split("#")[0])).resolve()
            assert target.exists(), (page, link)


def test_workshop_manifest_and_cached_render():
    build = ROOT/"presentation"
    published = json.loads((build/"workshop.json").read_bytes())
    for name, folder in (("workshop.blend","scenes"), ("workshop.png","images")):
        assert sha256((build/folder/name).read_bytes()).hexdigest() == published["outputs"][name]
    config = yaml.safe_load((ROOT/"config/workshop.yaml").read_bytes())
    with Image.open(build/"images/workshop.png") as image:
        assert image.size == (config["width"],config["height"])
        image.verify()
    with patch("working_workshop.subprocess.run") as render:
        workshop.main(filter="absent_from_scene")
        workshop.main()
        render.assert_not_called()
