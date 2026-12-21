"""Standalone OpenSCAD demonstrations using the same tool transforms as the fit sweep."""
import json
from pathlib import Path

import numpy as np
import trimesh
import yaml

from holder_fit import holder_transform, tool_pose
from part_details import ordered_references


def vector(data):
    return json.dumps(data, separators=(",", ":"), allow_nan=False)


def reference_module(source, details, key, ref):
    path, position, angles = tool_pose(source, details, ref)
    placement = holder_transform(position, angles)
    scene = trimesh.load_scene(path)
    yield f'// {ref["id"]}\nmodule tool_{key}() {{'
    for name in sorted(scene.graph.nodes_geometry):
        transform, geometry = scene.graph[name]
        part = scene.geometry[geometry].copy().apply_transform(transform)
        part.apply_scale(1000).apply_transform(placement)
        # GLB base colours are linear. OpenSCAD preview accepts display RGB.
        linear = part.visual.material.main_color[:3] / 255.0
        rgb = np.where(linear <= 0.0031308, 12.92*linear, 1.055*linear**(1/2.4)-0.055)
        points = vector(part.vertices.round(5).tolist())
        faces = vector(part.faces[:, ::-1].tolist())
        yield f'  color({vector(rgb.round(4).tolist())}) polyhedron(points={points},faces={faces},convexity=10);'
    yield '}'


def generate(folder, details):
    if details.get("tool_references"):
        references = ordered_references(details)
    elif details.get("tool_reference", {}).get("model_file"):
        references = [(details["taxonomy_15"], details["tool_reference"])]
    else:
        return
    source = folder.parents[1] / "config/part_details" / folder.name
    keys = [key for key, _ in references]
    lines = [
        "// OOMP Tools fit demonstration in mm. Print 3dpr.scad separately.",
        f'reference = "{keys[0]}"; // [{", ".join(keys)}]',
        "separation = DEFAULT_POSITION; // [0:1:100]",
        "show_tool = true;",
        "show_holder = true;",
        "/* [Hidden] */",
        "module scene() {",
        '  if (show_holder) color("#00b1b7") holder();',
        '  travel = min(1,max(0,separation/100));',
        f'  lift = {details["fit"]["insertion_lift_mm"]};',
    ]
    if details["style"] == "battery_pack":
        lines.append(f'  offset = [0, travel*(lift+{details["height"]*details["pitch_mm"]}), 0];')
    else:
        lines.append(f'  offset = [0, lift*min(1,travel*4), {details["depth"]}*max(0,(travel*4-1)/3)];')
    lines.append('  if (show_tool) translate(offset) {')
    for key in keys:
        lines.append(f'    if (reference == "{key}") tool_{key}();')
    lines.extend(['  }', '}', 'rotate([90,0,0]) scene();', 'module holder() {',
                  (folder/"3dpr.scad").read_text(encoding="utf8"), '}'])
    for key, ref in references:
        lines.extend(reference_module(source, details, key, ref))
    demo = "\n".join(lines)+"\n"
    for filename, amount in (("assembly.scad", 0), ("exploded.scad", 100)):
        (folder/filename).write_text(demo.replace("DEFAULT_POSITION", str(amount), 1), encoding="utf8")


def main(**kwargs):
    root = Path(kwargs.get("root", Path.cwd()))
    selected = kwargs.get("filter") or ""
    for path in sorted((root/"parts").glob("*/working.yaml")):
        if selected not in path.parent.name:
            continue
        details = yaml.safe_load(path.read_bytes()).get("oobb_details", {})
        if details.get("oobb_type") == "holder_tool_cordless":
            generate(path.parent, details)


if __name__ == "__main__":
    main()
