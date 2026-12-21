"""Project adapter for catalogues with one print-ready solid per design."""
import argparse
from pathlib import Path
import sys

import trimesh
import yaml
from part_details import definition_id, load_definitions

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    plates = []
    for definition in load_definitions(ROOT):
        part_id = definition_id(definition)
        if definition.get("oobb_type") != "holder_tool_cordless" or kwargs["filter"] not in part_id:
            continue
        source = Path("parts") / part_id / "3dpr.stl"
        parent = yaml.safe_load((ROOT / source.with_name("working.yaml")).read_bytes())
        piece, = parent["oobb_details"]["printed_pieces"]
        if piece["quantity"] != 1 or piece["source"] != source.stem:
            raise ValueError(f"Expected one complete printable holder for {part_id}")
        mesh = trimesh.load_mesh(ROOT / source)
        if not mesh.is_volume or mesh.body_count != 1:
            raise ValueError(f"Map the separate physical pieces and quantities for {part_id} in working_3mf.py")
        name = piece["name"]
        plates.append(SummaryPlate(
            part_id=part_id,
            name=name,
            pieces=[(name, mesh)],
            filaments=[piece["slot"]],
            source_stls=[source.as_posix()],
            notes="Print one holder with the flat wall face on the bed.",
        ))
    if not plates:
        return
    indexes = publish_print_projects(
        repo_root=ROOT, title=ROOT.name.replace("_", " "), plates=plates,
        template=ROOT / "source_file/print_profiles/default.3mf", full_catalogue=not kwargs["filter"],
    )
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    return indexes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
