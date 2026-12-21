"""OOBB full and half pitch grid shared by wall cradles."""


def mounting_sites(p, blocked):
    pitch = p["pitch_mm"]
    nx, ny = 2 * (p["width"] - 1), 2 * (p["height"] - 1)
    holes = []
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = (i - nx / 2) * pitch / 2, (j - ny / 2) * pitch / 2
            size = "m3" if i % 2 or j % 2 else "m6"
            radius = p[size + "_radius_mm"]
            head = p[size + "_head_radius_mm"]
            if blocked(p, abs(x), y, head + p["edge_radius_mm"]):
                if i in (0, nx) and j in (0, ny):
                    raise ValueError("Increase the plate to expose all four corner mounts")
                continue
            holes.append(dict(x=x, y=y, size=size, radius=radius))
    return holes


def plate(p):
    for key in ("width", "height"):
        p[key + "_mm"] = p[key] * p["pitch_mm"] - p["edge_reduction_mm"]
    e = p["edge_radius_mm"]
    if not (e < p["plate_mm"] < p["depth"] - 2*e and
            e < p["corner_radius_mm"] < min(p["width_mm"], p["height_mm"]) / 2):
        raise ValueError("Check plate thickness and corner radii")
    if (p["m6_radius_mm"] + p["m3_radius_mm"] >= p["pitch_mm"]/2 or
            max(p["m6_head_radius_mm"], p["m3_head_radius_mm"]) + e >
            (p["pitch_mm"] - p["edge_reduction_mm"])/2):
        raise ValueError("Screw clearances exceed the grid")


def sleeve(p):
    """Keep the OOBB outline and centre each corner seat on a full-pitch site."""
    plate(p)
    x = (p["width"]-1)*p["pitch_mm"]/2
    y = (p["height"]-1)*p["pitch_mm"]/2
    inset = (p["pitch_mm"] - p["edge_reduction_mm"])/2
    seat = p["cover_diameter_mm"]/2
    clearance = seat+p["edge_radius_mm"]
    # A larger corner radius can clip the outside diagonal of a seat.
    limit = inset - max(0, p["corner_radius_mm"]-inset)*(2**0.5-1)
    if not p["m6_head_radius_mm"] <= seat <= limit:
        raise ValueError("Insufficient front clearance for screw covers")
    return x, y, clearance


def sleeve_sites(p, blocked, make_body):
    """Test the actual rounded blank before placing any axial holes."""
    from .holder_solid import axial_clearance

    pitch = p["pitch_mm"]/2
    nx, ny = p["width"]-1, p["height"]-1
    distance = axial_clearance(make_body(p), p["depth"])
    holes = []
    # Half-pitch sites only occur between the outer M6 rows and columns.
    for i in range(-nx, nx+1):
        for j in range(-ny, ny+1):
            x, y = i*pitch, j*pitch
            gap = distance(x, y)
            corner = abs(i)==nx and abs(j)==ny
            primary = (i-nx)%2 == 0 and (j-ny)%2 == 0
            size = "m6" if primary else "m3"
            if gap > p["m3_radius_mm"] + 1e-5:
                if gap <= p[size+"_radius_mm"] + 1e-5:
                    size = "m3"
                hole = dict(x=x, y=y, size=size, radius=p[size+"_radius_mm"], depth_mm=p["depth"])
                if corner:
                    if size != "m6":
                        raise ValueError("Insufficient material for the corner bore")
                    hole["seat_diameter_mm"] = p["cover_diameter_mm"]
                holes.append(hole)
            elif corner and (x,y) not in p.get("short_corners", ()):
                raise ValueError("Corner mounting bore intersects opening")
            else:
                clear = p[size+"_head_radius_mm"] + p["edge_radius_mm"]
                if not blocked(p, x, y, clear):
                    holes.append(dict(x=x, y=y, size=size, radius=p[size+"_radius_mm"]))
    corners = {(i*pitch,j*pitch) for i in (-nx,nx) for j in (-ny,ny)}
    if not corners <= {(h["x"],h["y"]) for h in holes if h["size"] == "m6"}:
        raise ValueError("Expected four M6 mounting corners")
    return holes


def preview_plate(p):
    w, h = p["width_mm"], p["height_mm"]
    outline = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{p["corner_radius_mm"]}"/>'
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-w/2-1} {-h/2-1} {w+2} {h+2}">',
           f'<clipPath id="plate">{outline}</clipPath>',
           f'<g transform="scale(1,-1)" clip-path="url(#plate)" fill="#00b1b7">{outline}']
    for hole in p["holes"]:
        svg.append('<circle cx="{x}" cy="{y}" r="{radius}" fill="white"/>'.format(**hole))
    return svg
