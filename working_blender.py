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
            source = root / "config/part_details" / folder.name
            refs = details.get("tool_references") or {"": details["tool_reference"]}
            for index, (key, ref) in enumerate(sorted(refs.items())):
                path, rear, up, sign = tool_pose(source, details, ref)
                pitch = details.get("seat_pitch_deg", 0)
                # Rotate the inverted GLB about the shelf's transverse axis.
                angles = [90, -90+pitch, 90] if pitch else [0, sign*90, 180]
                tool = instance(path=path, rotation_deg=angles, position_mm=[0, -rear, up])
                name = "render_loaded" if not index else f"render_loaded_{key}"
                loaded = dict(settings, objects=[*settings["objects"], tool], save_scene=False,
                              views={name: recipe("blender", details["loaded_view"])})
                jobs.append((output, loaded))
    render(jobs, **kwargs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
