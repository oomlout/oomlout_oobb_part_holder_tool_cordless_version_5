"""Side-on supports use different bearing heights and a free central grip path."""
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestSideOn(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/side_on")
        self.values = read(self.helper.examples[0])

    def test_separate_seats(self):
        p = self.helper.run(**self.values)
        left, hook, collar = p["shelves"]
        self.assertLess(left[1], hook[0])
        self.assertAlmostEqual(hook[1]-hook[0], p["hook_width_mm"])
        self.assertEqual(hook[1], collar[0])
        self.assertAlmostEqual(hook[2]-collar[2], p["collar_drop_mm"])
        self.assertEqual(sum("seat_diameter_mm" in hole for hole in p["holes"]), 4)

    def test_room_for_rounds_and_lips(self):
        for change in (dict(hook_width_mm=2), dict(collar_drop_mm=1), dict(stop_rise_mm=0),
                       dict(seat_edge_mm=2), dict(hook_land_mm=self.values["depth"])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.helper.run(**{**self.values, **change})
