"""Short open guides supporting loose packs by the plastic around the slide."""
from ..holder_grid import preview_plate, sleeve, sleeve_sites


def blocked(p, x, y, clear):
    # The mouth is the narrowest point along the screw approach.
    u = abs(x)
    if u + clear <= p["inner"]:
        return False
    return u + clear > p["guide"] or y - clear < p["seat_y_mm"]


def action(**kwargs):
    p = kwargs.copy()
    x, _, clearance = sleeve(p)
    e = p["edge_radius_mm"]
    p["inner"] = p["slot_mm"]/2
    p["guide"] = p["guide_width_mm"]/2
    p["floor"] = p["seat_y_mm"] - p["deck_drop_mm"]
    if x - p["guide"] < clearance:
        raise ValueError("Keep the side guides clear of the corner covers")
    if min(p["height_mm"]/2 - p["seat_y_mm"], p["height_mm"]/2 + p["floor"],
           p["guide"] - p["deck_width_mm"]/2 - p["deck_drop_mm"]) <= 2*e:
        raise ValueError("Allow room for the ledges and their edge rounds")
    change = (p["release_gap_mm"]-p["slot_mm"])/2
    if (not 0 < change <= p["transition_mm"] or p["deck_drop_mm"] < e or
            p["deck_width_mm"]-p["release_gap_mm"] <= 2*2**0.5*e or
            p["release_end_mm"] <= p["plate_mm"] + 2*e or
            p["release_end_mm"] + p["transition_mm"] >= p["depth"] - 2*e):
        raise ValueError("Check the rear relief, taper and width of the lower ledge")
    from .solid import make_body
    p["holes"] = sleeve_sites(p, blocked, make_body)
    return p


def preview(p):
    svg = preview_plate(p)
    w, h = p["width_mm"]/2, p["height_mm"]/2
    a, b, c = p["inner"], p["deck_width_mm"]/2, p["guide"]
    y, f = p["seat_y_mm"], p["floor"]
    for sign in (-1, 1):
        svg.append(f'<path transform="scale({sign},1)" fill="#00696e" d="M{a} {-h} V{f} H{b} L{b+y-f} {y} H{c} V{h} H{w} V{-h} Z"/>')
    for hole in p["holes"]:
        if "depth_mm" in hole:
            svg.append('<circle cx="{x}" cy="{y}" r="{radius}" fill="white"/>'.format(**hole))
    return "".join(svg) + "</g></svg>"
