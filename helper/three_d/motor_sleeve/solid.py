"""Tapered sleeve with parallel vertical sides between its two circular ends."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.GC import GC_MakeArcOfCircle
from OCP.gp import gp_Pnt
from ..holder_solid import finish_sleeve, rounded


def section(p, z, r, lift=0):
    low = p["axis_y_mm"] + lift
    high = p["axis_y_mm"] + p["lift_room_mm"] + (p["root"] - r if p["stop_rise_mm"] else 0)
    wire = BRepBuilderAPI_MakeWire()
    for sign, y in ((1, high), (-1, low)):
        start = gp_Pnt(sign*r, y, z)
        end = gp_Pnt(-sign*r, y, z)
        arc = GC_MakeArcOfCircle(start, gp_Pnt(0, y+sign*r, z), end).Value()
        if sign == 1 and p["stop_rise_mm"]:
            wire.Add(BRepBuilderAPI_MakeEdge(start, end).Edge())
        else:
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
    rise = p["stop_rise_mm"]
    if rise:
        for lift in (0, rise):
            z = p["stop_start"] + lift
            r = p["root"] + (p["tip"]-p["root"])*(z-t)/(d-t)
            loft.AddWire(section(p, z, r, lift))
    loft.AddWire(section(p, d, p["tip"], rise))
    loft.Build()
    if rise and not p["open_top"]:
        # Keep the crown level as the lower seat tapers. Build the upper
        # arc in one span so the ramp stations never split the roof.
        roof = BRepOffsetAPI_ThruSections(True, True)
        for z, r in ((t, p["root"]), (d, p["tip"])):
            y = p["axis_y_mm"] + p["lift_room_mm"] + p["root"] - r
            start, end = gp_Pnt(r, y, z), gp_Pnt(-r, y, z)
            arc = GC_MakeArcOfCircle(start, gp_Pnt(0, y+r, z), end).Value()
            wire = BRepBuilderAPI_MakeWire()
            wire.Add(BRepBuilderAPI_MakeEdge(arc).Edge())
            wire.Add(BRepBuilderAPI_MakeEdge(end, start).Edge())
            roof.AddWire(wire.Wire())
        roof.Build()
        stock = BRepAlgoAPI_Cut(stock, roof.Shape()).Shape()
    slot = BRepPrimAPI_MakeBox(gp_Pnt(-x, -h/2-1, t), 2*x, h/2+1+p["axis_y_mm"]+rise, d-t+1).Shape()
    cut = BRepAlgoAPI_Cut(BRepAlgoAPI_Cut(stock, loft.Shape()).Shape(), slot)
    cut.SimplifyResult()
    return finish_sleeve(cut.Shape(), p)
