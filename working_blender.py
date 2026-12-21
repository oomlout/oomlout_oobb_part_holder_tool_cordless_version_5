"""Render only parts that opt in through their Blender mapping."""
import argparse
from pathlib import Path

from helper._framework.discovery import ROOT
from helper._framework.validation import read
from helper.blender.pipeline import instance, job, recipe, render


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    selected = kwargs.get("filter") or ""
    records = (
        (path.parent, read(path))
        for path in sorted((root / "parts").glob("*/working.yaml"))
        if selected in path.parent.name and b"blender:" in path.read_bytes()
    )
    jobs = []
    for folder, part in records:
        if "blender" not in part or not part.get("run_blender", True):
            continue
        output = folder / "three_d_model"
        settings = job(folder=folder, part=part)
        jobs.append((output, settings))
        details = part.get("oobb_details", {})
        if details.get("loaded_view"):
            from holder_fit import tool_pose
            from part_details import ordered_references
            source = root / "config/part_details" / folder.name
            refs = ordered_references(details) if details.get("tool_references") else [("", details["tool_reference"])]
            for index, (key, ref) in enumerate(refs):
                path, position, angles = tool_pose(source, details, ref)
                tool = instance(path=path, rotation_deg=angles, position_mm=position)
                name = "render_loaded" if not index else f"render_loaded_{key}"
                loaded = dict(settings, objects=[*settings["objects"], tool], save_scene=False,
                              views={name: recipe("blender", details["loaded_view"])})
                jobs.append((output, loaded))
    render(jobs, **kwargs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
