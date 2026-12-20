"""Swept clearance against a saved bare-tool reference, in millimetres."""
from hashlib import sha256
from math import cos, radians, sin

import manifold3d as md
import numpy as np
import trimesh

from helper._framework.validation import local


def tool_pose(source, p, ref):
    fit = p["fit"]
    path = local(source, ref["model_file"])
    if sha256(path.read_bytes()).hexdigest() != ref["model_sha256"]:
        raise ValueError("Tool reference changed. Review dimensions and pose before rebuilding.")
    if p["style"] == "battery_base":
        angle = radians(p.get("seat_pitch_deg", 0))
        t, y = p["plate_mm"], p["seat_y_mm"]
        dz, dy = ref["tool_rear_mm"]-t, ref["shoe_datum_y_mm"]-y
        return path, t+dz*cos(angle)-dy*sin(angle), y+dy*cos(angle)+dz*sin(angle), -1
    axis_height = ref["height_mm"] - p["head_diameter_mm"]/2
    return path, fit["tool_rear_mm"], p["axis_y_mm"] - fit["seat_drop_mm"] - axis_height, 1


def manifold(mesh):
    shape = md.Manifold(md.Mesh(mesh.vertices.astype("float32"), mesh.faces.astype("uint32")))
    if shape.status() != md.Error.NoError:
        raise ValueError("Invalid mesh for clearance check")
    return shape


def check_fit(mesh, source, p, ref):
    path, rear, up, sign = tool_pose(source, p, ref)
    fit = p["fit"]
    holder = manifold(mesh)
    scene = trimesh.load_scene(path)
    contacts = []
    sides = set()
    lift = fit["insertion_lift_mm"]
    pitch = radians(p.get("seat_pitch_deg", 0))
    for name in scene.graph.nodes_geometry:
        transform, key = scene.graph[name]
        part = scene.geometry[key].copy().apply_transform(transform)
        a, b, c = part.vertices.T * 1000
        part.vertices = np.column_stack((-sign*b, up-sign*a*cos(pitch)-c*sin(pitch),
                                         rear-c*cos(pitch)+sign*a*sin(pitch)))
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
        probe = tool.translate([0, -fit["contact_probe_mm"], 0])
        contact = holder ^ probe
        if contact.volume() > 1e-6:
            contacts.append(name)
            for piece in contact.decompose():
                lo, _, _, hi, _, _ = piece.bounding_box()
                if hi < 0:
                    sides.add("left")
                if lo > 0:
                    sides.add("right")
    expected = ref.get("expected_contacts", fit.get("expected_contacts"))
    if len(sides) != 2 or sorted(contacts) != sorted(expected):
        raise ValueError(f"{ref['id']} probe reached {contacts} on {sides}")
    return dict(reference=ref["id"], insertion_lift_mm=lift, contact_sides=sorted(sides),
                components=len(scene.graph.nodes_geometry), probe_contacts=sorted(contacts),
                scope="Bare tool. No wall hardware, fitted pack, belt clip or load test.")
