"""Two independent seats leave the grip, switches and light in the central opening."""
from ..holder_grid import preview_plate, sleeve, sleeve_sites


def blocked(p, x, y, clear):
    if x-clear < p["left_wall_x_mm"] or x+clear > p["right_wall_x_mm"]:
        return True
    if p["roof_mm"] and y+clear > p["ceiling"]:
        return True
    for left, right, level, land in p["shelves"]:
        if left < x+clear and x-clear < right and y-clear < level+p["stop_rise_mm"]:
            return True
    return False


def action(**kwargs):
    p = kwargs.copy()
    x, y, pad = sleeve(p)
    r, h = p["edge_radius_mm"], p["height_mm"]/2
    a, b = p["left_wall_x_mm"], p["right_wall_x_mm"]
    l, u = p["seat_edge_mm"], p["hook_edge_mm"]
    hook, drop = p["hook_width_mm"], p["collar_drop_mm"]
    rise = p["stop_rise_mm"]
    p["ceiling"] = h-p["roof_mm"]
    p["inner"] = (u-l)/2
    p["cut_bounds"] = (a-2*r, b+2*r)
    if not a+2*r < l < 0 < u < b-2*r or a+x < pad:
        raise ValueError("Leave room for the rear seat, grip, and left mounting pads")
    if min(rise, p["stop_land_mm"], p["hook_land_mm"],
           p["depth"]-p["plate_mm"]-rise-max(p["stop_land_mm"],p["hook_land_mm"])) <= 2*r:
        raise ValueError("Allow space for the lip ramps and rounds")
    p["shelves"] = [(a, l, p["seat_y_mm"], p["stop_land_mm"])]
    if hook or drop:
        if min(hook, drop, b-u-hook) <= 2*r:
            raise ValueError("Check the spindle hook and collar relief")
        p["shelves"].append((u, u+hook, p["hook_y_mm"], p["hook_land_mm"]))
    p["shelves"].append((u+hook, b, p["hook_y_mm"]-drop, p["hook_land_mm"]))
    if min(min(level+h, p["ceiling"]-level-rise) for _,_,level,_ in p["shelves"]) <= 2*r:
        raise ValueError("Insufficient material under seat or space above the lip")
    if b > x-pad:
        if b < p["width_mm"]/2+2*r or p["hook_y_mm"]+y < pad:
            raise ValueError("The open chuck end must clear the bottom mount")
        if p["roof_mm"]:
            if y-p["ceiling"] < pad:
                raise ValueError("Roof is too thin for top corner seat")
        else:
            p["short_corners"] = [(x,y)]
    from .solid import make_body
    p["holes"] = sleeve_sites(p, blocked, make_body)
    return p


def preview(p):
    svg = preview_plate(p)
    w, h = p["width_mm"]/2, p["height_mm"]/2
    svg.append('<g fill="#00696e" clip-path="url(#plate)">')
    svg.append(f'<path d="M{-w} {-h} H{p["left_wall_x_mm"]} V{p["ceiling"]} '
               f'H{p["right_wall_x_mm"]} V{-h} H{w} V{h} H{-w} Z"/>')
    for a, b, level, _ in p["shelves"]:
        svg.append(f'<path d="M{a} {-h} H{b} V{level+p["stop_rise_mm"]} H{a} Z"/>')
    for hole in p["holes"]:
        if "depth_mm" in hole:
            svg.append('<circle cx="{x}" cy="{y}" r="{radius}" fill="white"/>'.format(**hole))
    svg.append("</g>")
    return "".join(svg)+"</g></svg>"
