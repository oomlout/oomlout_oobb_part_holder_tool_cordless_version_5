import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from helper._framework.discovery import registry
from helper._framework.validation import read
from .. import holder_solid
from . import solid


class TestPack(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/battery_pack")
        self.values = read(self.helper.examples[0])

    def test_open_connector_and_shallow_sides(self):
        p = self.helper.run(**self.values)
        full = {(h["x"], h["y"]): h["size"] for h in p["holes"] if h.get("depth_mm") == p["depth"]}
        for x in (-52.5, 52.5):
            for y in (-7.5, 7.5):
                self.assertEqual(full[x, y], "m6")
        with TemporaryDirectory() as tmp:
            mesh = holder_solid.export(holder_solid.build(p, solid), Path(tmp))
            self.assertEqual(mesh.extents.tolist(), [119, 29, p["depth"]])
            self.assertTrue(mesh.is_volume)
            self.assertEqual(mesh.euler_number, 2-2*len(p["holes"]))
            # Rays from above should see the two levels, short sides and open slot.
            z = p["depth"]-8
            points = [[x, 50, z] for x in (-48, -38, -30, 30, 38, 48)]
            points.extend([[0, 50, z], [26, 50, z], [28, 50, 25], [-28, 50, 25]])
            hits, ids, _ = mesh.ray.intersects_location(points, [[0,-1,0]]*len(points), multiple_hits=False)
            self.assertEqual(set(ids), set(range(6)))
            np.testing.assert_allclose(hits[np.argsort(ids),1], [14.5,4,2,2,4,14.5])

    def test_bad_profiles(self):
        for changes in (dict(guide_width_mm=90), dict(slot_mm=61), dict(transition_mm=1),
                        dict(release_end_mm=89), dict(seat_y_mm=13), dict(deck_width_mm=61)):
            with self.assertRaises(ValueError):
                self.helper.run(**{**self.values, **changes})
