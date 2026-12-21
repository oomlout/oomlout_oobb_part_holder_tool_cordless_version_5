import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from helper._framework.discovery import registry
from helper._framework.validation import read
from .. import holder_solid
from . import solid


class TestBase(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/battery_base")
        self.values = read(self.helper.examples[0])

    def test_access(self):
        p = self.helper.run(**self.values)
        holes = {(h["x"], h["y"]): h["size"] for h in p["holes"]}
        full = {(h["x"], h["y"]) for h in p["holes"] if h.get("depth_mm") == p["depth"]}
        self.assertTrue({(x, y) for x in (-52.5, 52.5) for y in (-30, 30)} < full)
        self.assertTrue(all(abs(x) < p["guide"] for x, y in holes if (x, y) not in full))
        for x in (-52.5, 52.5):
            for y in (-30, 30):
                self.assertEqual(holes[x, y], "m6")
        for x in (-45, 45):
            for y in (-22.5, -15, -7.5, 0, 7.5, 15, 22.5):
                self.assertIn((x, y), full)
                self.assertEqual(holes[x, y], "m3")
        self.assertEqual(p["guide"]*2, 80)
        with TemporaryDirectory() as tmp:
            mesh = holder_solid.export(holder_solid.build(p, solid), Path(tmp))
            self.assertTrue(mesh.is_volume)
            self.assertEqual(mesh.euler_number, 2-2*len(holes))
            self.assertEqual(mesh.extents.tolist(), [119, 74, p["depth"]])
            # The outer wall and ceiling must reach the flat front face.
            import numpy as np
            rays = [[0, 34, 0], [-48, 0, 0], [48, 0, 0]]
            rays.extend([[x, y, 0] for x,y in full])
            origins = np.array(rays) + [0, 0, p["depth"]+1]
            hits, ids, _ = mesh.ray.intersects_location(origins, [[0,0,-1]]*len(rays), multiple_hits=False)
            self.assertEqual(set(ids), {0, 1, 2})
            np.testing.assert_allclose(hits[:,2], p["depth"])

    def test_continuous_pitch(self):
        p = self.helper.run(**dict(self.values, depth=90, seat_pitch_deg=2, stop_rise_mm=0, stop_land_mm=0))
        self.assertAlmostEqual(p["lip_y"] - p["seat_y_mm"], 2.93, places=2)
        self.assertTrue(any(h.get("depth_mm")==90 and h["size"]=="m3" for h in p["holes"]))
        self.assertGreater(sum(h.get("depth_mm")==90 and h["size"]=="m6" for h in p["holes"]), 4)

    def test_offset_shelves_and_reliefs(self):
        import numpy as np
        values = dict(self.values, slot_offset_mm=3, seat_rise_mm=0, relief_centres_mm=[20, 76],
                      relief_width_mm=12, relief_depth_mm=2)
        p = self.helper.run(**values)
        with TemporaryDirectory() as tmp:
            mesh = holder_solid.export(holder_solid.build(p, solid), Path(tmp))
            # Cast from inside the opening onto the two reliefs, middle seat and lip.
            points = [[x, 0, z] for x in (-32, 32) for z in (20, 50, 76, 112)]
            hits, ids, _ = mesh.ray.intersects_location(points, [[0,-1,0]]*len(points), multiple_hits=False)
            np.testing.assert_allclose(hits[np.argsort(ids),1], [-20,-18,-20,-9]*2)
            self.assertEqual(mesh.euler_number, 2-2*len(p["holes"]))
        for changes in (dict(relief_centres_mm=[20, 24]), dict(relief_centres_mm=[94]),
                        dict(relief_depth_mm=0), dict(seat_rise_mm=2), dict(slot_offset_mm=10)):
            with self.assertRaises(ValueError):
                self.helper.run(**{**values, **changes})

    def test_rejects_unsafe_dimensions(self):
        for changes in (dict(slot_mm=62), dict(width=6), dict(roof_mm=2), dict(cover_diameter_mm=19),
                        dict(stop_rise_mm=42), dict(seat_y_mm=-39)):
            with self.assertRaises(ValueError):
                self.helper.run(**{**self.values, **changes})
