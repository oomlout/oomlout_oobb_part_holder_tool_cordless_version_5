from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder
from OCP.TopAbs import TopAbs_FACE
from OCP.TopoDS import TopoDS

from helper._framework.discovery import registry
from helper._framework.validation import read
from .. import holder_solid
from . import solid


class TestSleeve(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/motor_sleeve")
        self.values = read(self.helper.examples[0])

    def test_seats(self):
        p = self.helper.run(**self.values)
        shape = holder_solid.build(p, solid)
        through = set()
        for item in holder_solid.members(shape, TopAbs_FACE):
            face = BRepAdaptor_Surface(TopoDS.Face_s(item))
            if face.GetType() == GeomAbs_Cylinder:
                cylinder = face.Cylinder()
                if (abs(cylinder.Radius()-p["m6_radius_mm"]) < 1e-5 and
                        abs(face.LastVParameter()-face.FirstVParameter()-p["depth"]) < 1e-5):
                    through.add(cylinder.Location().Coord()[:2])
        corners = {(x,y) for x in (-37.5,37.5) for y in (-37.5,37.5)}
        self.assertTrue(corners <= through)
        self.assertEqual(through, {(h["x"],h["y"]) for h in p["holes"]
                                   if "depth_mm" in h and h["size"]=="m6"})
        self.assertTrue(any(h["x"]==30 and h["y"]==30 and h["size"]=="m3"
                            and h.get("depth_mm")==p["depth"] for h in p["holes"]))
        with TemporaryDirectory() as tmp:
            mesh = holder_solid.export(shape, Path(tmp))
            self.assertEqual(mesh.extents.tolist(), [89, 89, p["depth"]])
            self.assertEqual(mesh.euler_number, 2-2*len(p["holes"]))
            # The cover footprint may bridge adjacent holes, but never the sleeve rim.
            flat = np.all(mesh.triangles[:,:,2] == p["depth"], axis=1)
            edges, counts = np.unique(mesh.edges_sorted[np.repeat(flat,3)], axis=0, return_counts=True)
            boundary = mesh.vertices[edges[counts == 1], :2]
            for hole in p["holes"]:
                if "depth_mm" in hole:
                    dist = np.linalg.norm(boundary[:,0] - [hole["x"],hole["y"]], axis=1)
                    boundary = boundary[dist > hole["radius"]+.01]
            for centre in corners:
                ends = boundary - centre
                a, b = ends[np.linalg.norm(ends[:,0], axis=1) > p["m6_radius_mm"]+.01].transpose(1,0,2)
                ab = b-a
                t = np.clip(-np.sum(a*ab, axis=1)/np.sum(ab*ab, axis=1), 0, 1)
                nearest = np.linalg.norm(a + ab*t[:,None], axis=1).min()
                self.assertGreaterEqual(nearest, p["cover_diameter_mm"]/2 - 0.015)

    def test_rejects_small_seats(self):
        for changes in (dict(height=5), dict(cover_diameter_mm=16), dict(width=5)):
            with self.assertRaises(ValueError):
                self.helper.run(**{**self.values, **changes})

    def test_invalid_lip_and_opening(self):
        for changes in (dict(stop_rise_mm=4), dict(stop_land_mm=6),
                        dict(open_top=True), dict(stop_rise_mm=9, stop_land_mm=6)):
            with self.assertRaises(ValueError):
                self.helper.run(**{**self.values, **changes})
