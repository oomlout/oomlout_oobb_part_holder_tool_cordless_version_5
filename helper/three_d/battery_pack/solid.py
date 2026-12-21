"""Open battery fork with a wider gap for the release at the wall end."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakePrism
from OCP.gp import gp_Pnt, gp_Vec

from ..holder_solid import finish_sleeve, rounded


def prism(points, vector):
    poly = BRepBuilderAPI_MakePolygon()
    for point in points:
        poly.Add(gp_Pnt(*point))
    poly.Close()
    return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(poly.Wire()).Face(), gp_Vec(*vector)).Shape()


def make_body(p):
    w, h, t, d = p["width_mm"], p["height_mm"], p["plate_mm"], p["depth"]
    shape = BRepPrimAPI_MakeBox(gp_Pnt(-w/2, -h/2, 0), w, h, d).Shape()
    shape = rounded(shape, p["corner_radius_mm"], lambda low, high: high > low)
    g, y, f = p["guide"], p["seat_y_mm"], p["floor"]
    b = p["deck_width_mm"]/2
    c = b + p["deck_drop_mm"]
    # Remove the roof entirely so the pack may extend any distance upward.
    profile = [(-g,h), (-g,y), (-c,y), (-b,f), (b,f), (c,y), (g,y), (g,h)]
    pocket = prism([(x,u,t) for x,u in profile], (0,0,d-t+1))
    a, r = p["inner"], p["release_gap_mm"]/2
    z = p["release_end_mm"]
    end = z + p["transition_mm"]
    outline = [(-r,t), (-r,z), (-a,end), (-a,d+1), (a,d+1), (a,end), (r,z), (r,t)]
    gap = prism([(x,-h,v) for x,v in outline], (0,2*h,0))
    cut = BRepAlgoAPI_Cut(BRepAlgoAPI_Cut(shape, pocket).Shape(), gap)
    cut.SimplifyResult()
    return finish_sleeve(cut.Shape(), p)
