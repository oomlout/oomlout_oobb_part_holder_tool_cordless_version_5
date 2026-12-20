"""Lay out the holder in print coordinates. All lengths after grid conversion are mm."""
from math import hypot, sqrt

from ..holder_grid import mounting_sites, plate, preview_plate


def blocked(p, x, y, clear):
    dx = max(0, p["inner"] - x, x - p["rail_outer_mm"])
    dy = max(0, p["rail_bottom_mm"] - y, y - p["rail_top_mm"])
    return hypot(dx, dy) < clear and hypot(x, y - p["axis_y_mm"]) + clear > p["tip"]


def action(**kwargs):
    p = kwargs.copy()
    plate(p)
    p["inner"] = p["neck_width_mm"] / 2 + p["neck_clearance_mm"]
    p["root"] = p["head_diameter_mm"] / 2 + p["root_allowance_mm"]
    p["tip"] = p["head_diameter_mm"] / 2 + p["tip_allowance_mm"]
    e, axis = p["edge_radius_mm"], p["axis_y_mm"]
    outer, bottom, top = p["rail_outer_mm"], p["rail_bottom_mm"], p["rail_top_mm"]
    if not (outer + 2*e < p["width_mm"]/2 and max(abs(top), abs(bottom)) + 2*e < p["height_mm"]/2):
        raise ValueError("Plate, corners and rails need room for the fillets")
    if not (p["inner"] + e < p["head_diameter_mm"]/2 and
            p["tip"] < p["root"] and bottom < top < axis and
            hypot(p["inner"], axis-top) < p["tip"] and
            hypot(outer-2*e, axis-top) > p["root"] and
            axis - sqrt(p["root"]**2 - p["inner"]**2) > bottom + 2*e):
        raise ValueError("Check motor support, taper and minimum rail wall")
    p["holes"] = mounting_sites(p, blocked)
    return p


def preview(p):
    r, a = p["tip"], p["axis_y_mm"]
    svg = preview_plate(p)
    x, y = p["inner"], p["rail_top_mm"]
    for sign in (-1, 1):
        svg.append(f'<path transform="scale({sign},1)" fill="#00696e" d="M{x} {p["rail_bottom_mm"]} H{p["rail_outer_mm"]} V{y} H{sqrt(r*r-(y-a)**2)} A{r} {r} 0 0 0 {x} {a-sqrt(r*r-x*x)} Z"/>')
    return "".join(svg) + "</g></svg>"
