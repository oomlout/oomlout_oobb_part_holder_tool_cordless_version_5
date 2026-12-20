"""Cut the grip slot and sloped shoe pocket from a full-depth sleeve."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakePrism
from OCP.gp import gp_Pnt, gp_Vec

from ..holder_solid import finish_sleeve, rounded


def prism(left, width, profile, slope=0):
    polygon = BRepBuilderAPI_MakePolygon()
    for z, y in profile:
        polygon.Add(gp_Pnt(left, y, z))
    polygon.Close()
    face = BRepBuilderAPI_MakeFace(polygon.Wire()).Face()
    return BRepPrimAPI_MakePrism(face, gp_Vec(width, width*slope, 0)).Shape()


def make_body(p):
    w, h, t, d = p["width_mm"], p["height_mm"], p["plate_mm"], p["depth"]
    g, x, y = p["guide"], p["inner"], p["seat_y_mm"]
    rise, start = p["stop_rise_mm"], p["stop_start"]
    stock = BRepPrimAPI_MakeBox(gp_Pnt(-w/2, -h/2, 0), w, h, d).Shape()
    stock = rounded(stock, p["corner_radius_mm"], lambda low, high: high > low)
    # Trim the pocket cutter from below to form the two shelves and front ramps.
    pocket = BRepPrimAPI_MakeBox(gp_Pnt(-g, y-1, t), 2*g, p["ceiling"]-y+1, d-t+1).Shape()
    span = g-x
    if rise:
        surface = [(t-1, y), (start, y), (start+rise, y+rise), (d+2, y+rise)]
    else:
        pitch = (p["lip_y"]-y)/(d-t)
        surface = [(t-1, y-pitch), (d+2, p["lip_y"]+2*pitch)]
    for sign in (-1, 1):
        wedge = prism(sign*x, sign*(span+1), surface+[(d+2, -h), (t-1, -h)], sign*p["slope"])
        pocket = BRepAlgoAPI_Cut(pocket, wedge).Shape()
    slot = BRepPrimAPI_MakeBox(gp_Pnt(-x, -h/2-1, t), 2*x, h/2+1+p["ceiling"], d-t+1).Shape()
    cut = BRepAlgoAPI_Cut(BRepAlgoAPI_Cut(stock, pocket).Shape(), slot)
    cut.SimplifyResult()
    return finish_sleeve(cut.Shape(), p)
