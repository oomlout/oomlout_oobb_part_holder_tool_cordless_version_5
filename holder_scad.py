"""OOBB construction for the shared holder family. All stations are in mm."""
import json
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

import oobb
import trimesh
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.StlAPI import StlAPI_Writer
from OCP.gp import gp_Pnt

from helper._framework.discovery import registry
from helper.three_d.holder_solid import read_tessellation


def plan(details):
    helper, _ = registry().select("three_d", details)
    if helper is None:
        raise ValueError("Declare the holder's three_d helper in its definition")
    p = helper.run(**{k: details[k] for k in helper.data["inputs"] if k in details})
    recipe = import_module(helper.module().__package__ + ".solid")
    return p, recipe


def clearance_module(p, recipe, **kwargs):
    """Use the fitted internal surfaces as one negative OOBB component.

    Clip the complement to the opening. The OOBB stock, cover lands and
    mounting holes are independent, editable solids in the resulting SCAD.
    """
    chord = kwargs.get("chord_mm", 0.015)
    width = max(p.get("guide", 0), p.get("root", 0)) + 2*p["edge_radius_mm"]
    height, rear, depth = p["height_mm"], p["plate_mm"], p["depth"]
    left, right = p.get("cut_bounds", (-width, width))
    # A through-side opening also exposes the outside R7 contour. Start
    # outside the back so a partial-height seam cannot split a corner.
    if right > p["width_mm"]/2:
        rear = 0
    limit = BRepPrimAPI_MakeBox(gp_Pnt(left, -height/2-1, rear-1),
                               right-left, height+2, depth-rear+2).Shape()
    void = BRepAlgoAPI_Cut(limit, recipe.make_body(p)).Shape()
    BRepMesh_IncrementalMesh(void, chord, False, 0.12, True)
    with TemporaryDirectory() as scratch:
        path = Path(scratch)/"clearance.stl"
        writer = StlAPI_Writer()
        writer.ASCIIMode = False
        if not writer.Write(void, str(path)):
            raise ValueError("Cannot tessellate the holder pocket")
        mesh = read_tessellation(path)
    # OpenSCAD polyhedra use clockwise winding when viewed from outside.
    points = json.dumps(mesh.vertices.round(6).tolist(), separators=(",", ":"))
    faces = json.dumps(mesh.faces[:, ::-1].tolist(), separators=(",", ":"))
    return ("module holder_clearance() {\n  polyhedron(points=" + points +
            ",\n    faces=" + faces + ", convexity=12);\n}\n")


def components(items):
    for item in items:
        if isinstance(item, list):
            yield from components(item)
        else:
            yield item


def add_grid(thing, p):
    # Get the whole standard lattice first. Filter both grids by the clearance
    # plan and emit the selected named holes at their individual drill depths.
    grid = oobb.oobb_easy(type="negative", shape="oobb_holes", both_holes=True,
                          holes="all", width=p["width"], height=p["height"], pos=[0,0,0])
    available = {(h["pos"][0], h["pos"][1], h["r"]) for h in components(grid)
                 if h["inclusion"] == "3dpr"}
    for h in p["holes"]:
        centre = h["x"], h["y"]
        if (*centre, h["radius"]) not in available:
            raise ValueError(f"{centre} {h['size']} disagrees with the OOBB v5 grid")
        if "seat_diameter_mm" in h:
            edge = p["edge_radius_mm"]
            oobb.append_full(thing, type="positive", shape="cylinder",
                             r=h["seat_diameter_mm"]/2, h=2*edge,
                             pos=[*centre, p["depth"]-2*edge])
        oobb.append_full(thing, type="negative", shape="oobb_hole", mode="3dpr",
                         radius_name=h["size"], pos=[*centre, -1],
                         depth=h.get("depth_mm", p["plate_mm"])+2)


def append_holder(thing, **kwargs):
    p, recipe = plan(kwargs)
    oobb.append_full(thing, type="positive", shape="oobb_rounded_rectangle_rounded",
                     size=[p["width_mm"], p["height_mm"], p["depth"]],
                     radius=p["corner_radius_mm"], radius_top=p["edge_radius_mm"],
                     radius_bottom=0, pos=[0,0,0])
    if p.get("cut_bounds", (0,0))[1] > p["width_mm"]/2:
        # The open end of the chuck pocket includes its R7 corners. Give the
        # cutter square stock there so two tessellated arcs cannot intersect.
        extra = p["corner_radius_mm"] + 2*p["edge_radius_mm"]
        oobb.append_full(thing, type="positive", shape="cube",
                         size=[extra, p["height_mm"], p["depth"]],
                         pos=[p["width_mm"]/2-extra, -p["height_mm"]/2, 0])
    # Keep the large polygon table out of the component metadata. Inline this
    # module in each standalone SCAD before publishing or compiling it.
    path = Path("parts/scad_reference")/(thing["id"] + "_clearance.scad")
    path.parent.mkdir(exist_ok=True)
    path.write_text(clearance_module(p, recipe), encoding="utf-8")
    oobb.append_full(thing, type="negative", shape="raw_scad", file=path.as_posix(),
                     module="holder_clearance", pos=[0,0,0])
    add_grid(thing, p)


def publish_scad(part, **kwargs):
    """Inline the two local OOBB modules for the parent and its indexed copy."""
    import re
    import shutil
    import subprocess
    generate_stl = kwargs.get("generate_stl", False)
    folder = Path("parts") / part["id"]
    source = folder / "3dpr.scad"
    modules = []
    def inline(match):
        path = (folder / match.group(1)).resolve()
        if path.parent != (folder.parent/"scad_reference").resolve():
            raise ValueError(f"Unexpected holder module {path}")
        modules.append(path.read_text(encoding="utf8"))
        return ""
    text = re.sub(r"(?m)^use <([^>]+)>;?$", inline, source.read_text(encoding="utf8"))
    if len(modules) != 2:
        raise ValueError("Expected an OOBB shell and one clearance module")
    source.write_text("// " + part["id"] + "\n" + text + "\n" + "\n".join(modules), encoding="utf-8")
    if generate_stl:
        openscad = shutil.which("openscad.com") or shutil.which("openscad")
        if not openscad:
            raise FileNotFoundError("OpenSCAD is required for production STL export")
        with TemporaryDirectory(dir=folder) as tmp:
            output = Path(tmp)/"3dpr.stl"
            subprocess.run([openscad, "--backend=Manifold", "--export-format", "binstl",
                            "-o", str(output), str(source)], check=True)
            mesh = trimesh.load_mesh(output)
            if not mesh.is_volume or mesh.body_count != 1:
                raise ValueError(f"{source} must produce a single watertight solid")
            output.replace(folder/"3dpr.stl")
