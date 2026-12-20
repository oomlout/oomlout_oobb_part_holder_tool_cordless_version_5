"""Publish individual, print-oriented tool holders from materialised OOMP records."""
from collections import Counter
from importlib import import_module
import json
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from jinja2 import Template
import numpy as np

from helper._framework.discovery import ROOT, registry
from helper._framework.validation import read
from helper.three_d import holder_solid as solid
from holder_fit import check_fit


def generate(folder, details, **kwargs):
    helper, _ = registry().select("three_d", details)
    if helper is None:
        raise ValueError(f"No cradle helper for {folder.name}")
    p = helper.run(**{k: details[k] for k in helper.data["inputs"] if k in details})
    recipe = import_module(helper.module().__package__ + ".solid")
    size = [p["width_mm"], p["height_mm"], p["depth"]]
    with TemporaryDirectory() as directory:
        stage = Path(directory)
        mesh = solid.export(solid.build(p, recipe), stage, **kwargs)
        if not np.allclose(mesh.extents, size, atol=0.001) or mesh.euler_number != 2-2*len(p["holes"]):
            raise ValueError("Unexpected envelope or number of through holes")
        # A short cutter can create a back bore closing against a projecting arm.
        # Test every centre line from the mouth through to the wall.
        origins = np.array([[h["x"], h["y"], p["depth"]+1] for h in p["holes"]])
        if mesh.ray.intersects_any(origins, np.tile([0, 0, -1], (len(origins), 1))).any():
            raise ValueError("An arm obstructs a mounting hole")
        counts = Counter(h["size"] for h in p["holes"])
        report = dict(size_mm=size, slot_mm=2*p["inner"], counts=counts,
                      holes_mm=p["holes"], volume_mm3=round(mesh.volume, 2))
        source = folder.parents[1] / "config/part_details" / folder.name
        if details.get("tool_reference", {}).get("model_file"):
            report["fit"] = check_fit(mesh, source, details, details["tool_reference"])
        if details.get("tool_references"):
            report["fits"] = {name: check_fit(mesh, source, details, ref)
                              for name, ref in details["tool_references"].items()}
        (stage / "geometry.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        for path in stage.iterdir():
            copyfile(path, folder / path.name)
    print(f"{folder.name}  {size} mm  {dict(counts)}")


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    selected = kwargs.get("filter") or ""
    label = root / "source_file/template_jinja/template_jinja_label_oomlout_76_2_mm_50_8_mm/working.svg.j2"
    for path in sorted((root / "parts").glob("*/working.yaml")):
        if selected not in path.parent.name:
            continue
        record = read(path)
        details = record.get("oobb_details", {})
        if details.get("oobb_type") == "holder_tool_cordless":
            generate(path.parent, details, **kwargs)
            template = Template(label.read_text(encoding="utf-8"), autoescape=True)
            path.with_name("label_oomp.svg").write_text(template.render(p=record), encoding="utf-8")


if __name__ == "__main__":
    main()
