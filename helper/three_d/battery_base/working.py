"""Inverted shoe sleeve. The slot and both bearing shelves are inside the shell."""
from math import cos, hypot, radians, tan

from ..holder_grid import preview_plate, sleeve, sleeve_sites


def blocked(p, x, y, clear):
    # Approach along Z through the tightest section at the mouth.
    if x + clear > p["guide"] or y + clear > p["ceiling"]:
        return True
    if x + clear <= p["inner"]:
        return False
    slope = p["slope"]
    stop = p["lip_y"] + slope*(x - p["inner"])
    return y - stop < clear*hypot(1, slope)


def action(**kwargs):
    p = kwargs.copy()
    x, _, clearance = sleeve(p)
    r = p["edge_radius_mm"]
    p["inner"] = p["slot_mm"]/2
    p["guide"] = p["max_shoe_mm"]/2 + p["side_clearance_mm"]
    p["ceiling"] = p["height_mm"]/2 - p["roof_mm"]
    p["stop_start"] = p["depth"] - p["stop_land_mm"] - p["stop_rise_mm"]
    if not p["slot_mm"] + 4*r < p["min_shoe_mm"] <= p["max_shoe_mm"]:
        raise ValueError("Insufficient support for the smaller shoe")
    if x - p["guide"] < clearance:
        raise ValueError("Move screw covers outside the tool opening")
    pitch = radians(p.get("seat_pitch_deg", 0))
    p["slope"] = p["seat_rise_mm"] / ((p["guide"]-p["inner"])*cos(pitch))
    p["lip_y"] = p["seat_y_mm"] + p["stop_rise_mm"] + (p["depth"]-p["plate_mm"])*tan(pitch)
    if p["stop_rise_mm"] or p["stop_land_mm"]:
        if pitch or min(p["stop_rise_mm"], p["stop_land_mm"]) <= 2*r:
            raise ValueError("Use either a continuous pitch or raised stops with room for fillets")
    if min(p["roof_mm"], p["height_mm"]/2 + p["seat_y_mm"],
           p["ceiling"] - p["lip_y"] - p["seat_rise_mm"]/cos(pitch),
           p["stop_start"] - p["plate_mm"]) <= 2*r:
        raise ValueError("Allow for the roof, stops and edge radii")
    from .solid import make_body
    p["holes"] = sleeve_sites(p, blocked, make_body)
    return p


def preview(p):
    svg = preview_plate(p)
    h, w = p["height_mm"]/2, p["width_mm"]/2
    x, g, top = p["inner"], p["guide"], p["ceiling"]
    lip = p["lip_y"]
    side = lip + p["slope"]*(g-x)
    svg.append(f'<path fill="#00696e" d="M{-w} {-h} H{-x} V{lip} L{-g} {side} V{top} H{g} V{side} L{x} {lip} V{-h} H{w} V{h} H{-w} Z"/>')
    for hole in p["holes"]:
        if "depth_mm" in hole:
            svg.append('<circle cx="{x}" cy="{y}" r="{radius}" fill="white"/>'.format(**hole))
    return "".join(svg) + "</g></svg>"
