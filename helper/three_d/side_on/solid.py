"""Cut a side profile with separate bearing heights and front lip stations."""
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt

from ..battery_base.solid import prism
from ..holder_solid import finish_sleeve, rounded


def make_body(p):
    w, h, t, d = p["width_mm"], p["height_mm"], p["plate_mm"], p["depth"]
    stock = BRepPrimAPI_MakeBox(gp_Pnt(-w/2, -h/2, 0), w, h, d).Shape()
    stock = rounded(stock, p["corner_radius_mm"], lambda low, high: high > low)
    left, right = p["left_wall_x_mm"], p["right_wall_x_mm"]
    top = p["ceiling"] if p["roof_mm"] else h/2+1
    void = BRepPrimAPI_MakeBox(gp_Pnt(left,-h/2-1,t), right-left, top+h/2+1, d-t+1).Shape()
    rise = p["stop_rise_mm"]
    for a,b,level,land in p["shelves"]:
        start = d-land-rise
        profile = [(t-1,level), (start,level), (start+rise,level+rise),
                   (d+2,level+rise), (d+2,-h), (t-1,-h)]
        void = BRepAlgoAPI_Cut(void, prism(a,b-a,profile)).Shape()
    cut = BRepAlgoAPI_Cut(stock,void)
    cut.SimplifyResult()
    return finish_sleeve(cut.Shape(),p)
