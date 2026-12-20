"""Tapered sleeve with parallel vertical sides between its two circular ends."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.GC import GC_MakeArcOfCircle
from OCP.gp import gp_Pnt
from ..holder_solid import finish_sleeve, rounded


def section(p, z, r):
    low = p["axis_y_mm"]
    high = low + p["lift_room_mm"]
    wire = BRepBuilderAPI_MakeWire()
    for sign, y in ((1, high), (-1, low)):
        start = gp_Pnt(sign*r, y, z)
        end = gp_Pnt(-sign*r, y, z)
        arc = GC_MakeArcOfCircle(start, gp_Pnt(0, y+sign*r, z), end).Value()
        wire.Add(BRepBuilderAPI_MakeEdge(arc).Edge())
        wire.Add(BRepBuilderAPI_MakeEdge(end, gp_Pnt(-sign*r, low if sign==1 else high, z)).Edge())
    return wire.Wire()


def make_body(p):
    w, h, t, d = p["width_mm"], p["height_mm"], p["plate_mm"], p["depth"]
    x = p["inner"]
    stock = BRepPrimAPI_MakeBox(gp_Pnt(-w/2, -h/2, 0), w, h, d).Shape()
    stock = rounded(stock, p["corner_radius_mm"], lambda low, high: high > low)
    loft = BRepOffsetAPI_ThruSections(True, True)
    loft.AddWire(section(p, t, p["root"]))
    loft.AddWire(section(p, d, p["tip"]))
    loft.Build()
    slot = BRepPrimAPI_MakeBox(gp_Pnt(-x, -h/2-1, t), 2*x, h/2+1+p["axis_y_mm"], d-t+1).Shape()
    cut = BRepAlgoAPI_Cut(BRepAlgoAPI_Cut(stock, loft.Shape()).Shape(), slot)
    cut.SimplifyResult()
    return finish_sleeve(cut.Shape(), p)
