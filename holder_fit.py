"""Swept clearance against a saved bare-tool reference, in millimetres."""
from hashlib import sha256
from math import cos, radians, sin

import manifold3d as md
import numpy as np
import trimesh

from helper._framework.validation import local


def tool_pose(source, p, ref):
    """Return a common Blender pose for rendering and sweeping the GLB."""
    fit = p["fit"]
    path = local(source, ref["model_file"])
    if sha256(path.read_bytes()).hexdigest() != ref["model_sha256"]:
        raise ValueError("Tool reference changed. Review dimensions and pose before rebuilding.")
    if p["style"] == "battery_pack":
        up = p["seat_y_mm"] + fit["seat_gap_mm"] + ref["shoulder_mm"] - ref.get("seat_drop_mm", 0)
        return path, [0, -fit["origin_z_mm"], up], fit["rotation_deg"]
    if p["style"] == "battery_base":
        pitch = p.get("seat_pitch_deg", 0)
        if "bearing_height_mm" in ref:
            if pitch or p["seat_rise_mm"]:
                raise ValueError("An explicit bearing height requires level shelves")
            up = p["seat_y_mm"] + fit["seat_gap_mm"] - ref["bearing_height_mm"]
            return path, [ref["origin_x_mm"], -ref["origin_z_mm"], up], ref["rotation_deg"]
        angle = radians(pitch)
        t, y = p["plate_mm"], p["seat_y_mm"]
        dz, dy = ref["tool_rear_mm"]-t, ref["shoe_datum_y_mm"]-y
        rear = t + dz*cos(angle) - dy*sin(angle)
        up = y + dy*cos(angle) + dz*sin(angle)
        return path, [0, -rear, up], [90, -90+pitch, 90] if pitch else [0, -90, 180]
    axis_height = ref["height_mm"] - p["head_diameter_mm"]/2
    up = p["axis_y_mm"] - fit["seat_drop_mm"] - axis_height
    if p["style"] == "side_on":
        return path, [fit["tool_rear_x_mm"], -p["axis_z_mm"], up], [0, 90, -90]
    return path, [0, -fit["tool_rear_mm"], up], [0, 90, 180]


def holder_transform(position, angles):
    """Convert GLB Y-up to Blender Z-up, apply the pose, then use holder Z-out."""
    to_blender = trimesh.transformations.rotation_matrix(radians(90), [1, 0, 0])
    pose = trimesh.transformations.euler_matrix(*np.radians(angles))
    pose[:3, 3] = position
    return to_blender.T @ pose @ to_blender


def manifold(mesh):
    shape = md.Manifold(md.Mesh(mesh.vertices.astype("float32"), mesh.faces.astype("uint32")))
    if shape.status() != md.Error.NoError:
        raise ValueError("Invalid mesh for clearance check")
    return shape


def check_fit(mesh, source, p, ref):
    path, position, angles = tool_pose(source, p, ref)
    fit = p["fit"]
    holder = manifold(mesh)
    scene = trimesh.load_scene(path)
    contacts = []
    sides = set()
    stop_sides = set()
    stop_contacts = set()
    spans = {}
    lift = fit["insertion_lift_mm"]
    placement = holder_transform(position, angles)
    for name in scene.graph.nodes_geometry:
        transform, key = scene.graph[name]
        part = scene.geometry[key].copy().apply_transform(transform)
        part.apply_scale(1000).apply_transform(placement)
        if part.bounds[0, 2] < 0:
            raise ValueError(f"{name} crosses the wall plane")
        if part.bounds[0, 2] > p["depth"] or part.bounds[1, 1]+lift < mesh.bounds[0, 1]:
            continue
        tool = manifold(part)
        raised = tool.translate([0, lift, 0])
        # Convex envelopes per component bound both continuous translations.
        for start, end in ((raised.translate([0, 0, p["depth"]]), raised), (raised, tool)):
            sweep = md.Manifold.batch_hull([start, end])
            if (holder ^ sweep).volume() > 1e-6:
                raise ValueError(f"{name} obstructs insertion or lowering")
        contact = holder ^ tool.translate([0, -fit["contact_probe_mm"], 0])
        if contact.volume() > 1e-6:
            contacts.append(name)
            for side, start_z, end_z in contact_regions(contact):
                sides.add(side)
                low, high = spans.get(side, (start_z, end_z))
                spans[side] = [min(low, start_z), max(high, end_z)]
        if fit.get("forward_probe_mm"):
            pulled = tool.translate([0, 0, fit["forward_probe_mm"]])
            probe = holder ^ pulled
            if name in fit.get("excluded_stop_contacts", ()) and probe.volume() > 1e-6:
                raise ValueError(f"Pull would load {name}")
            for side, _, end_z in contact_regions(probe):
                land = p.get("hook_land_mm", p["stop_land_mm"]) if side == "right" else p["stop_land_mm"]
                ramp_start = p["depth"] - land - p["stop_rise_mm"]
                if end_z >= ramp_start:
                    stop_sides.add(side)
                    stop_contacts.add(name)
    expected = ref.get("expected_contacts", fit.get("expected_contacts"))
    if len(sides) != 2 or sorted(contacts) != sorted(expected):
        raise ValueError(f"{ref['id']} probe reached {contacts} on {sides}")
    result = dict(reference=ref["id"], insertion_lift_mm=lift, contact_sides=sorted(sides),
                  components=len(scene.graph.nodes_geometry), probe_contacts=sorted(contacts),
                  scope="Bare tool. No wall hardware, fitted pack, belt clip or load test.")
    if p["style"] == "battery_pack":
        midpoint = fit["origin_z_mm"] + ref["length_mm"]/2
        if not all(lo < midpoint < hi for lo, hi in spans.values()):
            raise ValueError(f"{ref['id']} support misses the pack length midpoint")
        result["length_midpoint_z_mm"] = midpoint
        result["probe_spans_z_mm"] = {key: [round(z, 2) for z in spans[key]] for key in sorted(spans)}
        result["scope"] = "Pack reference only. No wall hardware, electrical or load test."
    if fit.get("forward_probe_mm"):
        if len(stop_sides) != 2:
            raise ValueError(f"{ref['id']} straight pull missed a front stop")
        result.update(forward_probe_mm=fit["forward_probe_mm"], stop_sides=sorted(stop_sides),
                      stop_contacts=sorted(stop_contacts))
    return result


def contact_regions(contact):
    for piece in contact.decompose():
        if piece.volume() > 1e-6:
            lo, _, start_z, hi, _, end_z = piece.bounding_box()
            if hi < 0:
                yield "left", start_z, end_z
            if lo > 0:
                yield "right", start_z, end_z
