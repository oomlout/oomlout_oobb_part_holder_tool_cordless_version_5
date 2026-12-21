"""Cycles workshop illustration. Run via working_workshop.py."""
import json
from math import radians, pi
from pathlib import Path
import sys

import bpy
from mathutils import Vector, Euler, Matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "components"))
from render_printed_pieces import load_meshes, setup_scene, surface


def mm(xyz):
    return Vector(xyz) * .001


def finish(name, colour, roughness=.42, metal=0):
    srgb = bytes.fromhex(colour)
    linear = [((v/255 + .055) / 1.055)**2.4 if v > 10 else v/3294.6 for v in srgb]
    mat = surface(dict(linear=linear, roughness=roughness, metallic=metal))
    mat.name = name
    mat.diffuse_color = (*linear, 1)
    return mat


def timber():
    mat = finish("Oiled maple", "DDA876")
    tree = mat.node_tree
    texture = tree.nodes.new("ShaderNodeTexNoise")
    texture.inputs["Scale"].default_value = 3.5
    texture.inputs["Detail"].default_value = 5
    mapping = tree.nodes.new("ShaderNodeVectorMath")
    mapping.operation = "MULTIPLY"
    mapping.inputs[1].default_value = (1.6, 35, 9)
    coords = tree.nodes.new("ShaderNodeTexCoord")
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (.31, .135, .046, 1)
    ramp.color_ramp.elements[1].color = (.94, .67, .38, 1)
    tree.links.new(coords.outputs["Object"], mapping.inputs[0])
    tree.links.new(mapping.outputs[0], texture.inputs["Vector"])
    tree.links.new(texture.outputs["Fac"], ramp.inputs["Fac"])
    tree.links.new(ramp.outputs["Color"], tree.nodes["Principled BSDF"].inputs["Base Color"])
    for n, x in zip((coords, mapping, texture, ramp), (-1100, -890, -690, -450)):
        n.location = (x, 260)
    return mat


def collection(name):
    group = bpy.data.collections.new(name)
    scene.collection.children.link(group)
    bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[name]
    return group


def detail(obj, name, mat, bevel):
    obj.name = name
    obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft edge", "BEVEL")
        mod.width = bevel / 1000
        mod.segments = 3
        obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
    return obj


def box(name, pos, dims, mat, bevel=.5, angle=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=mm(pos))
    obj = bpy.context.object
    obj.data.transform(Matrix.Diagonal((*mm(dims), 1)))
    obj.rotation_euler.z = radians(angle)
    return detail(obj, name, mat, bevel)


def cylinder(name, pos, radius, height, mat, n=48, rotation=(0,0,0), bevel=.15, end=None):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=radius/1000,
        radius2=(radius if end is None else end)/1000, depth=height/1000,
        location=mm(pos), rotation=rotation)
    return detail(bpy.context.object, name, mat, bevel)


def parent(name):
    obj = bpy.data.objects.new(name, None)
    obj.empty_display_size = .025
    bpy.context.collection.objects.link(obj)
    return obj


def mount(group, number):
    collection(f"{number:02}  {group['label']}")
    root = parent(group["label"])
    root["OOMP ID"] = group["part"]
    for spec in group["meshes"]:
        for obj, _, _ in load_meshes(spec, 0):
            obj.parent = root
            if spec["surface"]:
                obj.data.materials[0].name = "OOBB teal · PLA"
                obj.data.materials[0].diffuse_color = (*spec["surface"]["linear"], 1)
                obj.name = group["label"]
    x, h = group["at"]
    if group["place"] == "wall":
        for a,b,c in group["seats"]:
            cylinder("Socket head", (a,b-2,c), 5,4,steel,rotation=(pi/2,0,0),bevel=.55).parent = root
            cylinder("Hex recess", (a,b-4,c), 2.5,.1,ink,6,(pi/2,0,0),0).parent = root
        root.location = mm((x,0,h))
    else:
        root.rotation_euler = Euler((pi if "reference" in group else 0, 0, radians(group["angle"])))
        bpy.context.view_layer.update()
        points = [obj.matrix_world @ Vector(p) for obj in root.children for p in obj.bound_box]
        low, high = (Vector(fn(v[i] for v in points) for i in range(3)) for fn in (min, max))
        root.location = mm((x,h,0)) - Vector(((low.x+high.x)/2, (low.y+high.y)/2, low.z))


def workbench():
    collection("09  Maple bench and wall")
    wood = timber()
    enamel = finish("Warm porcelain", "EDE8DC", .68)
    box("Wall", (0,16,300), (2300,22,1250), ink)
    for z in range(60, 620, 120):
        box("Painted slat", (0,4,z), (2300,8,118.7), enamel, .65)
    for i in range(15):
        box("Maple", ((i*137)%353,-28-56*i,-20), (2000,56,40), wood, .22)
    box("Back rail", (0,-6,13), (2000,12,26), wood, 1.1)
    collection("10  Cutting mat and steel rule")
    grid = finish("Pale mint ink", "91BDB6")
    mat = finish("Deep green vinyl", "134144", .66)
    box("Self healing mat", (12,-244,1.5), (490,338,3), mat, 1.4)
    # Combine the printed lines into a single mesh.
    verts, faces = [], []
    def line(x,y,w,h,z):
        i = len(verts)
        verts.extend(mm(p) for p in ((x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z)))
        faces.append((i,i+1,i+2,i+3))
    def markings(name, material):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(verts, [], faces)
        obj = bpy.data.objects.new(name,mesh)
        bpy.context.collection.objects.link(obj)
        obj.data.materials.append(material)
        verts.clear()
        faces.clear()
        return obj
    for i in range(48):
        line(-223+i*10,-404,.55 if i%5==0 else .19,320,3.02)
    for i in range(33):
        line(-223,-404+i*10,470,.55 if i%5==0 else .19,3.02)
    markings("Centimetre grid", grid)
    rule = box("Brushed steel rule", (52,-210,3.65), (310,28,1.3), steel, .35, -10)
    for i in range(301):
        line(i-150,-14,.16,9 if i%10==0 else 6 if i%5==0 else 3,.66)
        line(i-150,11,.14,3,.66)
    markings("Etched divisions", ink).parent = rule
    collection("11  Marking and driving tools")
    yellow = finish("Pencil lacquer", "F5B018")
    pencil = parent("Carpenter pencil")
    for title, mid, length, matl, r, tip in (
        ("Graphite",-87,5,ink,.2,1.2), ("Cedar",-77,15,wood,1.2,4),
        ("Lacquer",8,155,yellow,4,4), ("Ferrule",88,5,steel,4,4), ("End",94,7,ink,4,4)):
        cylinder(title,(mid,0,0),r,length,matl,6,(0,pi/2,0),.08,tip).parent = pencil
    pencil.rotation_euler.z = radians(9)
    pencil.location = mm((-107,-145,7))
    rack = parent("Driver bits")
    box("Bit rail",(0,0,10),(146,33,20),ink,3).parent = rack
    box("Index stripe",(0,-16.5,10),(131,.3,2),yellow,.1).parent = rack
    for i in range(11):
        x = 12*(i-5)
        height = 15+6*(i//4)
        cylinder("Bit socket",(x,0,20),5.2,3,steel).parent = rack
        cylinder("Hex shank",(x,0,21+height/2),3.6,height,steel,6).parent = rack
        cylinder("Driver shoulder",(x,0,24+height),3.1,6,steel,12,end=1.55).parent = rack
        cylinder("Tip",(x,0,29+height),1.55,4,ink,6).parent = rack
    rack.location = mm((115,-106,3))
    rack.rotation_euler.z = radians(-5)
    for i in range(3):
        key = parent("Hex key")
        radius = 3-.4*i
        length = 106-i*15
        cylinder("Long leg",(length/2,0,0),radius,length,steel,6,(0,pi/2,0)).parent = key
        cylinder("Return",(0,13,0),radius,28,steel,6,(pi/2,0,0)).parent = key
        key.location = mm((-185+i*19,-329+i*23,3+radius))
        key.rotation_euler.z = radians(-15)
    # Shop tools standing in a knurled tin, left of the spare cradle.
    cylinder("Tool tin",(-437,-276,51),36,102,ink,bevel=1.8)
    cylinder("Rim",(-437,-276,102),37,3,steel,bevel=1)
    cylinder("Inside",(-437,-276,103.6),34,.3,ink,bevel=0)
    for z in (5,10,15,86,91,96):
        cylinder("Rib",(-437,-276,z),36.6,2,ink,bevel=.8)
    for x,y,h,tilt in ((-22,1,68,-14),(16,12,88,7),(17,-12,45,18)):
        driver = parent("Screwdriver")
        cylinder("Handle",(0,0,h-14),11,61,ink,10,bevel=3).parent = driver
        for z in (h+10,h-35):
            cylinder("Band",(0,0,z),11.4,5,yellow,10,bevel=1).parent = driver
        cylinder("Shaft",(0,0,h-85),3,84,steel).parent = driver
        driver.location = mm((-437+x,-276+y,104))
        driver.rotation_euler.y = radians(tilt)
    for x, y, h in ((-5,-14,70),(4,-15,57),(-7,16,95)):
        cylinder("Pencil",(-437+x,-276+y,103+h/2),4,h,yellow,6).rotation_euler.x = radians(4)
    for i, (x, y) in enumerate(((50,-308), (85,-324), (113,-297), (154,-322), (176,-299))):
        r = 7+i*.9
        z = 18+i
        cylinder("Socket", (x,y,3+z/2),r,z,steel,bevel=1.2)
        cylinder("Socket recess", (x,y,3+z),r*.78,.16,ink,6)
        cylinder("Drive ring", (x,y,8),r+.18,2,ink)


def camera_and_light():
    collection("12  Camera and light")
    scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (.76,.83,1,1)
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = .44
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    scene.view_settings.exposure = -.9
    aim = mm((-18,-95,135))
    bpy.ops.object.camera_add(location=aim + Vector((.52,-2.4,.72)))
    camera = bpy.context.object
    camera.name = "Workshop overview"
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 1.055
    camera.rotation_euler = (aim-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.camera = camera
    for name, pos, energy, size, colour in (
        ("Window",(-.66,-.58,.9),23,.62,(1,.91,.81)),
        ("Sky",(.73,-.54,.56),11,.68,(.73,.85,1)),
        ("Task light",(.1,-.09,.8),7,.45,(1,.96,.87))):
        bpy.ops.object.light_add(type="AREA", location=pos)
        lamp = bpy.context.object
        lamp.name = name
        lamp.data.shape = "DISK"
        lamp.data.size = size
        lamp.data.energy = energy
        lamp.data.color = colour
        lamp.rotation_euler = (aim-lamp.location).to_track_quat("-Z","Y").to_euler()
    bpy.ops.object.select_all(action="DESELECT")
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.overlay.show_overlays = False
                area.spaces.active.shading.color_type = "MATERIAL"


if __name__ == "__main__":
    spec = Path(sys.argv[-1])
    job = json.loads(spec.read_bytes())
    scene = setup_scene(job)
    steel = finish("Satin steel", "B4BBC1", .3, .81)
    ink = finish("Black oxide", "20262D", .36, .25)
    for number, group in enumerate(job["groups"], 1):
        mount(group, number)
    workbench()
    camera_and_light()
    scene.render.filepath = str(spec.with_name("workshop.png"))
    bpy.ops.render.render(write_still=True)
    scene.render.filepath = "//../images/workshop.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(spec.with_name("workshop.blend")), compress=True)
