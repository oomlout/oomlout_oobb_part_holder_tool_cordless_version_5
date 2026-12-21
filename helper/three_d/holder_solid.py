"""Open Cascade solid for the wall-mounted holders. The back is the XY plane."""
from OCP.BRep import BRep_Tool, BRep_Builder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.TopAbs import TopAbs_EDGE, TopAbs_SOLID
from OCP.TopExp import TopExp
from OCP.TopTools import TopTools_IndexedMapOfShape
from OCP.TopoDS import TopoDS, TopoDS_Compound
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir


def members(shape, kind):
    items = TopTools_IndexedMapOfShape()
    TopExp.MapShapes_s(shape, kind, items)
    return items


def rounded(shape, radius, select):
    fillet = BRepFilletAPI_MakeFillet(shape)
    for item in members(shape, TopAbs_EDGE):
        edge = TopoDS.Edge_s(item)
        z = [BRep_Tool.Pnt_s(vertex(edge)).Z() for vertex in
             (TopExp.FirstVertex_s, TopExp.LastVertex_s)]
        if select(min(z), max(z)) and not fillet.Contour(edge):
            fillet.Add(radius, edge)
    fillet.Build()
    if not fillet.IsDone():
        raise ValueError(f"Cannot round {fillet.NbContours()} contours at R{radius}")
    return fillet.Shape()


def axis(x, y, z):
    return gp_Ax2(gp_Pnt(x, y, z), gp_Dir(0, 0, 1))


def finish_sleeve(shape, p):
    """Keep the front flat under each cover where the edge round runs into it."""
    e = p["edge_radius_mm"]
    shape = rounded(shape, e, lambda low, high: low > 0)
    x = (p["width"]-1)*p["pitch_mm"]/2
    y = (p["height"]-1)*p["pitch_mm"]/2
    for u in (-x, x):
        for v in (-y, y):
            if (u,v) in p.get("short_corners", ()):
                continue
            pad = BRepPrimAPI_MakeCylinder(axis(u, v, p["depth"]-2*e),
                                          p["cover_diameter_mm"]/2, 2*e).Shape()
            join = BRepAlgoAPI_Fuse(shape, pad)
            join.SimplifyResult()
            shape = join.Shape()
    return shape


def body(p, make_rail):
    w, h, t = p["width_mm"], p["height_mm"], p["plate_mm"]
    r = p["edge_radius_mm"]
    plate = BRepPrimAPI_MakeBox(gp_Pnt(-w/2, -h/2, 0), w, h, t).Shape()
    plate = rounded(plate, p["corner_radius_mm"], lambda low, high: high > low)
    plate = rounded(plate, r, lambda low, high: low > 0)
    inner, outer = p["inner"], p["rail_outer_mm"]
    for left in (-outer, inner):
        rail = make_rail(p, left)
        rail = rounded(rail, r, lambda low, high: high > t+1e-5)
        plate = BRepAlgoAPI_Fuse(plate, rail).Shape()
    # Blend the two root contours into the plate. Its perimeter is already tangent.
    return rounded(plate, r, lambda low, high: low > t-1e-5 and high < t+1e-5)


def axial_clearance(shape, depth):
    """Minimum distance to any wall, fillet or pocket along the complete drill axis."""
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    from OCP.GeomAbs import GeomAbs_Plane
    from OCP.TopAbs import TopAbs_FACE

    walls = TopoDS_Compound()
    builder = BRep_Builder()
    builder.MakeCompound(walls)
    for item in members(shape, TopAbs_FACE):
        surface = BRepAdaptor_Surface(TopoDS.Face_s(item))
        if surface.GetType() == GeomAbs_Plane:
            plane = surface.Plane()
            z = plane.Location().Z()
            if abs(plane.Axis().Direction().Z()) > 1-1e-9 and min(abs(z), abs(z-depth)) < 1e-6:
                continue  # Only the two outer end planes may be pierced.
        builder.Add(walls, item)
    measure = BRepExtrema_DistShapeShape()
    measure.LoadS1(walls)

    def distance(x, y):
        line = BRepBuilderAPI_MakeEdge(gp_Pnt(x, y, 0), gp_Pnt(x, y, depth)).Edge()
        measure.LoadS2(line)
        if not measure.Perform():
            raise ValueError(f"Cannot measure bore clearance at {(x,y)}")
        return measure.Value()
    return distance


def build(p, recipe):
    base = recipe.make_body(p) if hasattr(recipe, "make_body") else body(p, recipe.make_rail)
    tools = TopoDS_Compound()
    builder = BRep_Builder()
    builder.MakeCompound(tools)
    for hole in p["holes"]:
        cutter = BRepPrimAPI_MakeCylinder(axis(hole["x"], hole["y"], -1),
                                         hole["radius"], hole.get("depth_mm", p["plate_mm"])+2).Shape()
        builder.Add(tools, cutter)
    shape = BRepAlgoAPI_Cut(base, tools).Shape()
    if members(shape, TopAbs_SOLID).Extent() != 1 or not BRepCheck_Analyzer(shape).IsValid():
        raise ValueError("Expected one valid solid")
    return shape


def export_step(shape, folder):
    step = STEPControl_Writer()
    if (step.Transfer(shape, STEPControl_AsIs) != IFSelect_RetDone or
            step.Write(str(folder / "3dpr.step")) != IFSelect_RetDone):
        raise IOError("STEP export failed")


def read_tessellation(path):
    """Remove collapsed triangles and pairs of coincident, opposed faces at fillet tangencies."""
    import numpy as np
    import trimesh
    mesh = trimesh.load_mesh(path)
    mesh.update_faces(mesh.nondegenerate_faces())
    if not mesh.is_watertight:
        _, groups, counts = np.unique(np.sort(mesh.faces, axis=1), axis=0,
                                      return_counts=True, return_inverse=True)
        twins = counts[groups] == 2
        if twins.any():
            normals = mesh.face_normals[twins][np.argsort(groups[twins])]
            if not np.allclose(normals[::2], -normals[1::2]):
                raise ValueError("Unexpected overlapping tessellation faces")
            mesh.update_faces(~twins)
    mesh.remove_unreferenced_vertices()
    if not mesh.is_volume:
        raise ValueError("Open or inverted tessellation")
    return mesh


def export(shape, folder, **kwargs):
    """Standalone helper previews/tests. Production STL is compiled by working_scad."""
    tolerance = kwargs.get("chord_mm", 0.015)
    export_step(shape, folder)
    BRepMesh_IncrementalMesh(shape, tolerance, False, 0.12, True)
    writer = StlAPI_Writer()
    writer.ASCIIMode = False
    if not writer.Write(shape, str(folder / "3dpr.stl")):
        raise IOError("STL export failed")
    path = folder / "3dpr.stl"
    mesh = read_tessellation(path)
    if mesh.body_count != 1:
        raise ValueError("Invalid STL after removing collapsed triangles")
    mesh.export(path)
    return mesh

