"""Resolve real holder and reference poses, then build the editable workshop."""
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import tempfile

import yaml

from helper.blender.pipeline import instance, WORKER
from holder_fit import tool_pose
from part_details import definition_id

ROOT = Path(__file__).resolve().parent


def digest(path):
    data = path.read_bytes()
    if path.suffix in (".py", ".yaml"):
        data = data.replace(b"\r\n", b"\n")
    return sha256(data).hexdigest()


def resolve(root, layout):
    groups = []
    for place in ("wall", "bench"):
        for item in layout[place]:
            part = item["part"]
            folder = root / "parts" / part
            p = yaml.safe_load((folder / "working.yaml").read_bytes())["oobb_details"]
            if definition_id(p) != part:
                raise ValueError(f"Check workshop ID {part}")
            report = json.loads((folder / "geometry.json").read_bytes())
            meshes = []
            seats = []
            label = p["title"]
            if place == "wall" or "reference" not in item:
                stl = folder / "3dpr.stl"
                if digest(stl) != report["stl_sha256"]:
                    raise ValueError(f"Stale fit report for {part}")
                meshes.append(instance(path=stl, rotation_deg=[90, 0, 0]))
            if place == "wall":
                for hole in report["holes_mm"]:
                    if (hole["size"] == "m6" and abs(hole["x"]) == (p["width"]-1)*p["pitch_mm"]/2
                            and abs(hole["y"]) == (p["height"]-1)*p["pitch_mm"]/2):
                        seats.append([hole["x"], -hole.get("depth_mm", p["plate_mm"]), hole["y"]])
                if len(seats) != 4:
                    raise ValueError(f"Expected four mounting points for {part}")
            if place == "wall" or "reference" in item:
                ref = p["tool_references"][item["reference"]] if "reference" in item else p["tool_reference"]
                path, position, angles = tool_pose(root / "config/part_details" / part, p, ref)
                meshes.append(instance(path=path, position_mm=position, rotation_deg=angles))
                if "reference" in item:
                    label += " · " + item["reference"].upper()
            groups.append(dict(item, place=place, label=label, meshes=meshes, seats=seats))
    return groups


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT)).resolve()
    preview = kwargs.get("preview", False)
    layout = yaml.safe_load((root / "config/workshop.yaml").read_bytes())
    selection = kwargs.get("filter") or ""
    if not any(selection in item["part"] for key in ("wall", "bench") for item in layout[key]):
        return
    script = root / "presentation/scripts/workshop.py"
    job = dict(layout, groups=resolve(root, layout))
    cache = root / "build/workshop"
    cache.mkdir(parents=True, exist_ok=True)
    output = cache if preview else root / "presentation"
    targets = [output / "images/workshop.png", output / "scenes/workshop.blend"]
    signature = output / "workshop.json"
    inputs = [script, WORKER, Path(__file__)]
    inputs.extend(Path(mesh["path"]) for group in job["groups"] for mesh in group["meshes"])
    inputs.extend(root / relative for relative in ("config/workshop.yaml", "holder_fit.py", "helper/blender/pipeline.py",
                                                   "helper/material/palette.yaml"))
    hashes = {p.resolve().relative_to(root).as_posix(): digest(p) for p in inputs}
    resolved = json.dumps(job, sort_keys=True).replace(json.dumps(str(root))[1:-1], ".")
    hashes["resolved_poses"] = sha256(resolved.replace("\\\\", "/").encode()).hexdigest()
    if not preview and signature.exists() and all(p.is_file() for p in targets):
        previous = json.loads(signature.read_bytes())
        if (not kwargs.get("force") and previous["inputs"] == hashes
                and previous["outputs"] == {p.name: digest(p) for p in targets}):
            return
    if preview:
        job.update(width=1200, height=675, samples=8)
    exe = kwargs.get("blender") or os.environ.get("BLENDER_EXE") or "blender"
    with tempfile.TemporaryDirectory(dir=cache) as temp:
        spec = Path(temp) / "job.json"
        spec.write_text(json.dumps(job, allow_nan=False), encoding="utf8")
        with (cache / "blender.log").open("w") as log:
            subprocess.run([exe, "-b", "--factory-startup", "--python-exit-code", "1",
                            "--python", str(script), "--", str(spec)], stdout=log, stderr=subprocess.STDOUT, check=True)
        for target in targets:
            target.parent.mkdir(parents=True, exist_ok=True)
            (spec.parent / target.name).replace(target)
    signature.write_text(json.dumps(dict(inputs=hashes, outputs={p.name: digest(p) for p in targets}),
                                    indent=2, sort_keys=True) + "\n", encoding="utf8", newline="\n")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--force", action="store_true")
    main(**vars(parser.parse_args()))
