"""Full-depth wrap with front cover seats and a clear handle path."""
from math import hypot

from ..holder_grid import sleeve_sites, sleeve, preview_plate


def action(**kwargs):
    p = kwargs.copy()
    x, y, clearance = sleeve(p)
    p["inner"] = p["neck_width_mm"]/2 + p["neck_clearance_mm"]
    p["root"] = p["head_diameter_mm"]/2 + p["root_allowance_mm"]
    p["tip"] = p["head_diameter_mm"]/2 + p["tip_allowance_mm"]
    low = p["axis_y_mm"]
    high = low + p["lift_room_mm"]
    e = p["edge_radius_mm"]
    if not p["inner"] + 2*e < p["head_diameter_mm"]/2 <= p["tip"] < p["root"]:
        raise ValueError("Check support width and taper")
    rise, land = p["stop_rise_mm"], p["stop_land_mm"]
    p["stop_start"] = p["depth"] - rise - land
    if (rise or land) and min(rise, land, p["stop_start"]-p["plate_mm"], p["lift_room_mm"]-rise) <= 2*e:
        raise ValueError("Allow room for the lip, edge rounds and lifted insertion")
    if p["open_top"]:
        if not p["height_mm"]/2 < low or low+rise-(p["tip"]**2-p["inner"]**2)**0.5 > p["height_mm"]/2-2*e:
            raise ValueError("Keep the motor axis above the open cradle and the lip below its rim")
    elif p["height_mm"]/2 - high < p["root"] + 2*e:
        raise ValueError("Insufficient roof above the sleeve")
    if min(p["width_mm"]/2, p["height_mm"]/2+low) < p["root"]+2*e:
        raise ValueError("Insufficient wall around the sleeve")
    front_high = high + (p["root"]-p["tip"] if rise else 0)
    dy = min(max(low+rise-v, 0, v-front_high) for v in (-y, y))
    if min(x-p["inner"], hypot(x, dy) - p["tip"]) < clearance:
        raise ValueError("Insufficient front clearance for screw covers")

    def blocked(p, u, v, clearance):
        # Use a conservative corridor for screw heads through the entire
        # taper: the lowest roof centre and the smallest radius together.
        in_slot = abs(u)+clearance <= p["inner"] and v < low
        radial = hypot(u, max(low+rise-v, 0, v-high))
        return not in_slot and radial+clearance > p["tip"]

    from .solid import make_body
    p["holes"] = sleeve_sites(p, blocked, make_body)
    return p


def preview(p):
    svg = preview_plate(p)
    x, r, y = p["inner"], p["tip"], p["axis_y_mm"]
    h, w = p["height_mm"]/2, p["width_mm"]/2
    high = y + p["lift_room_mm"] + (p["root"]-r if p["stop_rise_mm"] else 0)
    y += p["stop_rise_mm"]
    bottom = y - (r*r-x*x)**0.5
    svg.append(f'<path fill="#00696e" d="M{-w} {-h} H{-x} V{bottom} A{r} {r} 0 0 0 {-r} {y} V{high} A{r} {r} 0 0 0 {r} {high} V{y} A{r} {r} 0 0 0 {x} {bottom} V{-h} H{w} V{h} H{-w} Z"/>')
    for hole in p["holes"]:
        if "depth_mm" in hole:
            svg.append('<circle cx="{x}" cy="{y}" r="{radius}" fill="white"/>'.format(**hole))
    return "".join(svg) + "</g></svg>"
