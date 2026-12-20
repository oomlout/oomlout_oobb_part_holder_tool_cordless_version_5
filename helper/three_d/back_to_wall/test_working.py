from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
from .. import holder_solid as solid
from . import solid as recipe


class CradleTests(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/back_to_wall")
        self.values = read(self.helper.examples[0])

    def test_grid(self):
        p = self.helper.run(**self.values)
        locations = {(h["x"], h["y"]): h["size"] for h in p["holes"]}
        self.assertEqual(len(locations), len(p["holes"]))
        for x in (-45, 45):
            for y in (-30, 30):
                self.assertEqual(locations[x, y], "m6")
        for (x, y), size in locations.items():
            self.assertEqual(locations[-x, y], size)
            self.assertEqual(size, "m3" if x % 15 or y % 15 else "m6")
        self.assertNotIn((30, -15), locations)

    def test_another_tool(self):
        values = dict(self.values, width=8, height=6, depth=90, neck_width_mm=42)
        p = self.helper.run(**values)
        self.assertEqual((p["width_mm"], p["height_mm"], p["inner"]), (119, 89, 23))
        with TemporaryDirectory() as tmp:
            mesh = solid.export(solid.build(p, recipe), Path(tmp))
            self.assertTrue(mesh.is_volume)
            self.assertEqual(mesh.euler_number, 2-2*len(p["holes"]))
            self.assertEqual(mesh.bounds.tolist(), [[-59.5, -44.5, 0], [59.5, 44.5, 90]])

    def test_invalid(self):
        for edit in (dict(depth=6), dict(width=5), dict(neck_width_mm=58), dict(rail_top_mm=12)):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                self.helper.run(**{**self.values, **edit})
