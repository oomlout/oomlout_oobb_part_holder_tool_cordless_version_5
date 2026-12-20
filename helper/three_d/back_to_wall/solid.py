"""Tapered concave motor seats."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCone
from OCP.gp import gp_Pnt

from ..holder_solid import axis


def make_rail(p, left):
    t, d = p["plate_mm"], p["depth"]
    bottom, top = p["rail_bottom_mm"], p["rail_top_mm"]
    inner, outer = p["inner"], p["rail_outer_mm"]
    cone = BRepPrimAPI_MakeCone(axis(0, p["axis_y_mm"], t), p["root"], p["tip"], d-t).Shape()
    stock = BRepPrimAPI_MakeBox(gp_Pnt(left, bottom, t), outer-inner, top-bottom, d-t).Shape()
    return BRepAlgoAPI_Cut(stock, cone).Shape()
