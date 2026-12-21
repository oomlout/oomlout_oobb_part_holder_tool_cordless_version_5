"""Check every published holder against the populated design and the tested STL."""
from hashlib import sha256
import json
from pathlib import Path
import unittest

import yaml

from part_details import TAXONOMY, definition_id, load_definitions

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def plate_sources(folder):
    data = yaml.safe_load((folder / "plates.yaml").read_bytes())
    for volume in data["files"]:
        assert digest(folder / volume["file"]) == volume["sha256"]
        for plate in volume["plates"]:
            yield plate["part_id"], plate["source_sha256"]


class HolderCatalogueTests(unittest.TestCase):
    def test_side_on_bearings_and_stops(self):
        import numpy as np
        import trimesh
        for p in load_definitions(ROOT):
            if p.get("style") != "side_on":
                continue
            with self.subTest(name=definition_id(p)):
                folder = ROOT/"parts"/definition_id(p)
                mesh = trimesh.load_mesh(folder/"3dpr.stl")
                report = json.loads((folder/"geometry.json").read_bytes())
                fit = report["fit"]
                self.assertEqual(fit["contact_sides"], ["left", "right"])
                self.assertCountEqual(fit["probe_contacts"], p["fit"]["expected_contacts"])
                self.assertTrue(set(fit["stop_contacts"]).isdisjoint(p["fit"].get("excluded_stop_contacts", [])))
                # Sample each bearing and raised land from inside the opening.
                arm = p["hook_width_mm"]
                seats = [((p["left_wall_x_mm"]+p["seat_edge_mm"])/2, p["seat_y_mm"], p["stop_land_mm"]),
                         (p["hook_edge_mm"]+(arm/2 if arm else 5), p["hook_y_mm"], p["hook_land_mm"])]
                if arm:
                    seats.append((p["hook_edge_mm"]+arm+4, p["hook_y_mm"]-p["collar_drop_mm"], p["hook_land_mm"]))
                origins, levels = [], []
                for x,y,land in seats:
                    origins.extend([[x,p["axis_y_mm"],p["axis_z_mm"]], [x,p["axis_y_mm"],p["depth"]-land/2]])
                    levels.extend([y, y+p["stop_rise_mm"]])
                xyz, ids, _ = mesh.ray.intersects_location(origins, [[0,-1,0]]*len(origins), multiple_hits=False)
                np.testing.assert_allclose(xyz[np.argsort(ids),1], levels, atol=0.025)
                x, y = (mesh.extents[:2]-14)/2
                corners = {(h["x"],h["y"]):h.get("depth_mm",p["plate_mm"]) for h in report["holes_mm"]
                           if h["size"]=="m6" and abs(h["x"])==x and abs(h["y"])==y}
                expected = {(i*x,j*y):p["depth"] for i in (-1,1) for j in (-1,1)}
                if not p["roof_mm"] and p["right_wall_x_mm"] > mesh.extents[0]/2:
                    expected[x,y] = p["plate_mm"]
                self.assertEqual(corners,expected)

    def test_openings_and_lips_on_print_mesh(self):
        import numpy as np
        import trimesh
        for source in load_definitions(ROOT):
            if source.get("oobb_type") != "holder_tool_cordless":
                continue
            compact = source.get("taxonomy_10") == "compact"
            motor = source["style"] == "back_to_wall" and source.get("stop_rise_mm")
            if not (compact or motor):
                continue
            with self.subTest(name=definition_id(source)):
                folder = ROOT / "parts" / definition_id(source)
                mesh = trimesh.load_mesh(folder/"3dpr.stl")
                w, h, d = mesh.extents
                if compact:
                    self.assertIn(source["height"], range(2, 5))
                    self.assertFalse(mesh.ray.intersects_any([[0, h, d/2]], [[0,-1,0]])[0])
                if motor:
                    # Measure the seat on either side of the handle, before and after the ramp.
                    r = source["head_diameter_mm"]/2
                    rise = source["stop_rise_mm"]
                    start = d-source["stop_land_mm"]-rise
                    margin = 2*source["edge_radius_mm"]
                    x = source["neck_width_mm"]/2+source["neck_clearance_mm"]+margin
                    rays, expected = [], []
                    for z, lift in [(start-margin, 0), (d-margin, rise)]:
                        fraction = (z-source["plate_mm"])/(d-source["plate_mm"])
                        radius = r + (1-fraction)*source["root_allowance_mm"] + fraction*source["tip_allowance_mm"]
                        for u in (-x, x):
                            rays.append([u, source["axis_y_mm"], z])
                            expected.append(source["axis_y_mm"]+lift-np.sqrt(radius**2-x**2))
                    hits, ids, _ = mesh.ray.intersects_location(rays, [[0,-1,0]]*4, multiple_hits=False)
                    np.testing.assert_allclose(hits[np.argsort(ids),1], expected, atol=0.08)

    def test_production_files_match_fitted_geometry(self):
        designs = {}
        for source in load_definitions(ROOT):
            if source.get("oobb_type") != "holder_tool_cordless":
                continue
            name = definition_id(source)
            with self.subTest(name=name):
                folder = ROOT / "parts" / name
                for base in ("parts_source", "parts"):
                    record = yaml.safe_load((ROOT / base / name / "working.yaml").read_bytes())
                    details = record["oobb_details"]
                    self.assertTrue(details["run_scad"])
                    self.assertEqual(details["printed_pieces"][0]["index"], 1)
                    for key in (*TAXONOMY, "width", "height", "depth"):
                        if key in source:
                            self.assertEqual(details[key], source[key])
                report = json.loads((folder / "geometry.json").read_bytes())
                for suffix in ("scad", "stl"):
                    filename = f"3dpr.{suffix}"
                    self.assertEqual(digest(folder / filename), report[f"{suffix}_sha256"])
                    self.assertEqual(digest(folder / "part_1" / filename), report[f"{suffix}_sha256"])
                scad = (folder / "3dpr.scad").read_text(encoding="utf8")
                self.assertNotRegex(scad, r"\b(?:use|include)\s*<|\bimport\s*\(")
                leaf = ROOT / "navigation_oobb"
                for key in TAXONOMY:
                    if record.get(key):
                        leaf /= record[key]
                self.assertEqual((leaf / "oomp_id.txt").read_text().strip(), name)
                self.assertEqual(digest(leaf / "3dpr.stl"), report["stl_sha256"])
                designs[name] = [report["stl_sha256"]]
                self.assertEqual(list(plate_sources(folder)), [(name, designs[name])])
                if source.get("tool_reference", {}).get("model_file"):
                    self.assertIn("fit", report)
                self.assertEqual(set(report.get("fits", {})), set(source.get("tool_references", {})))
                if source.get("loaded_view"):
                    together = (folder / "assembly.scad").read_text(encoding="utf8")
                    exploded = (folder / "exploded.scad").read_text(encoding="utf8")
                    self.assertIn(scad, together)
                    self.assertIn("separation = 0;", together)
                    self.assertEqual(together.replace("separation = 0;", "separation = 100;"), exploded)
                    for ref in (source.get("tool_references") or {"tool": source["tool_reference"]}).values():
                        self.assertIn(ref["id"], together)
                    if source.get("fit", {}).get("forward_probe_mm"):
                        self.assertEqual(report["fit"]["stop_sides"], ["left", "right"])
                        self.assertTrue(report["fit"]["stop_contacts"])
                    count = len(report.get("fits", {})) or 1
                    images = list((folder/"three_d_model").glob("render_loaded*.png"))
                    self.assertEqual(len(images), count)
        self.assertTrue(designs)
        self.assertCountEqual(plate_sources(ROOT / "output/main"), designs.items())
