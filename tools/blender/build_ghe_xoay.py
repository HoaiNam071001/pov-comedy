"""Dựng bản thô Ghế xoay, ghế cũ có mắt và rig đồ vật."""
import math
import sys

import bpy


GRAY = (0.075, 0.075, 0.075, 1.0)  # #4A4A4A, linear
RED = (0.646, 0.047, 0.028, 1.0)  # #C0392B, linear
WHITE = (0.91, 0.875, 0.79, 1.0)
BROWN = (0.20, 0.088, 0.034, 1.0)
BLACK = (0.012, 0.014, 0.016, 1.0)


def material(name, color, roughness=0.62, worn=False):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color, mat.use_nodes = color, True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    if worn:
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 38
        noise.inputs["Detail"].default_value = 3
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.22
        ramp.color_ramp.elements[0].color = (0.035, 0.035, 0.035, 1)
        ramp.color_ramp.elements[1].position = 0.8
        ramp.color_ramp.elements[1].color = color
        links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.13
        bump.inputs["Distance"].default_value = 0.004
        links.new(noise.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def box(name, loc, dims, mat, bevel=0.025):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    mod = obj.modifiers.new("Rounded edges", "BEVEL")
    mod.width, mod.segments = bevel, 4
    obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return obj


def sphere(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    obj = bpy.context.object
    obj.name, obj.scale = name, scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def rod(name, start, end, radius, mat):
    delta = Vector(end) - Vector(start)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=delta.length,
                                        location=(Vector(start) + Vector(end)) / 2)
    obj = bpy.context.object
    obj.name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.data.materials.append(mat)
    obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return obj


def seam(name, points, mat, thickness=0.005):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions, curve.resolution_u = "3D", 12
    curve.bevel_depth, curve.bevel_resolution = thickness, 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, co in zip(spline.points, points):
        point.co = (*co, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def make_rig(weighted):
    bpy.ops.object.armature_add(location=(0, 0, 0))
    arm = bpy.context.object
    arm.name, arm.data.name = "rig", "ghe_xoay_rig"
    bpy.ops.object.mode_set(mode="EDIT")
    bones = arm.data.edit_bones
    root = bones[0]
    root.name, root.head, root.tail = "root", (0, 0, 0), (0, 0, 0.10)
    specs = {"seat": (0, 0, 0.46), "backrest": (0, 0.11, 0.66),
             "eye_L": (-0.072, -0.10, 0.83), "eye_R": (0.072, -0.10, 0.83)}
    for name, head in specs.items():
        bone = bones.new(name)
        bone.head, bone.tail, bone.parent = head, (head[0], head[1], head[2] + 0.06), root
    bpy.ops.object.mode_set(mode="OBJECT")
    for obj, bone_name in weighted.items():
        obj.parent = arm
        mod = obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm
        group = obj.vertex_groups.new(name=bone_name)
        group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    bpy.ops.object.empty_add(type="ARROWS", location=(0, -0.36, 0.82))
    pov = bpy.context.object
    pov.name = "pov_eye"
    pov.rotation_euler = (math.pi / 2, 0, 0)


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0
    fabric = material("Worn charcoal upholstery | #4A4A4A", GRAY, worn=True)
    red = material("Faded red piping | #C0392B", RED, 0.48)
    metal = material("Aged dark steel", (0.075, 0.082, 0.09, 1), 0.38)
    rubber = material("Worn caster rubber", (0.025, 0.028, 0.03, 1), 0.82)
    white = material("Warm eye white", WHITE, 0.25)
    brown = material("Brown iris", BROWN, 0.24)
    black = material("Black pupil", BLACK, 0.2)
    glint = material("Eye catchlight", (1, 0.98, 0.9, 1), 0.12)
    weighted = {}

    # Silhouette: floor at z=0, top just below 1 m, face points toward -Y.
    weighted[box("backrest_cushion", (0, 0.112, 0.706), (0.49, 0.16, 0.49), fabric, 0.105)] = "backrest"
    weighted[box("backrest_red_edge", (0, 0.105, 0.709), (0.515, 0.145, 0.515), red, 0.105)] = "backrest"
    weighted[box("backrest_front_pad", (0, 0.022, 0.706), (0.465, 0.035, 0.455), fabric, 0.09)] = "backrest"

    # Cushion and curved seam form the character's mouth.
    weighted[box("seat_red_edge", (0, -0.105, 0.439), (0.56, 0.43, 0.15), red, 0.073)] = "seat"
    weighted[box("seat_cushion", (0, -0.108, 0.449), (0.535, 0.415, 0.145), fabric, 0.075)] = "seat"
    seam("seat_mouth_seam", [(-0.19, -0.319, 0.493), (-0.12, -0.322, 0.477),
                              (0, -0.323, 0.469), (0.12, -0.322, 0.477),
                              (0.19, -0.319, 0.493)], red, 0.006)

    # Eyes sit high on the backrest, with layered iris, pupil, and highlights.
    for side, x in (("L", -0.071), ("R", 0.071)):
        eye = sphere(f"eye_{side}", (x, -0.009, 0.835), (0.052, 0.035, 0.058), white)
        weighted[eye] = f"eye_{side}"
        sphere(f"iris_{side}", (x + 0.008, -0.040, 0.834), (0.026, 0.012, 0.030), brown)
        sphere(f"pupil_{side}", (x + 0.010, -0.050, 0.834), (0.013, 0.007, 0.017), black)
        sphere(f"glint_{side}", (x + 0.002, -0.056, 0.848), (0.006, 0.004, 0.007), glint)

    # Central swivel post and a five spoke star base; no arms or limbs.
    rod("gas_lift", (0, 0, 0.13), (0, 0, 0.37), 0.032, metal)
    sphere("swivel_hub", (0, 0, 0.115), (0.075, 0.075, 0.045), metal)
    for i in range(5):
        angle = math.tau * i / 5
        end = (0.34 * math.cos(angle), 0.34 * math.sin(angle), 0.071)
        rod(f"base_spoke_{i+1}", (0, 0, 0.11), end, 0.025, metal)
        # Wheel axle and double discs give each tip a readable caster.
        wheel_pos = (end[0], end[1], 0.047)
        sphere(f"caster_{i+1}", wheel_pos, (0.048, 0.035, 0.047), rubber)
        sphere(f"caster_cap_{i+1}", (end[0], end[1] - 0.025, 0.047),
               (0.023, 0.012, 0.023), metal)

    make_rig(weighted)
    bpy.ops.wm.save_as_mainfile(filepath=parse_output())


def parse_output():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        raise SystemExit("Dùng: blender -b --python build_ghe_xoay.py -- <đường_dẫn.blend>")
    return args[0]


from mathutils import Vector

build()
