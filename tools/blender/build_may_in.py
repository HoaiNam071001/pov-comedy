"""Dựng Máy in già, vật liệu cũ và rig theo quy ước đồ vật của dự án."""
import math
import sys

import bpy


BEIGE = (0.851, 0.796, 0.690, 1.0)  # #D9CBB0
CHARCOAL = (0.102, 0.106, 0.110, 1.0)
WHITE = (0.91, 0.875, 0.79, 1.0)
BROWN = (0.20, 0.088, 0.034, 1.0)
BLACK = (0.012, 0.014, 0.016, 1.0)


def material(name, color, roughness=0.55, worn=False):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    if worn:
        tex = nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 34
        tex.inputs["Detail"].default_value = 4
        tex.inputs["Roughness"].default_value = 0.72
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.24
        ramp.color_ramp.elements[0].color = (0.38, 0.29, 0.18, 1)
        ramp.color_ramp.elements[1].position = 0.78
        ramp.color_ramp.elements[1].color = color
        links.new(tex.outputs["Fac"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
        rough = nodes.new("ShaderNodeMapRange")
        rough.inputs["From Min"].default_value = 0.2
        rough.inputs["From Max"].default_value = 0.8
        rough.inputs["To Min"].default_value = 0.38
        rough.inputs["To Max"].default_value = 0.88
        links.new(tex.outputs["Fac"], rough.inputs["Value"])
        links.new(rough.outputs["Result"], bsdf.inputs["Roughness"])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.12
        bump.inputs["Distance"].default_value = 0.008
        links.new(tex.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def box(name, loc, dims, mat, bevel=0.025):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    mod = obj.modifiers.new("Soft rounded edges", "BEVEL")
    mod.width, mod.segments = bevel, 5
    obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return obj


def sphere(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def arc(name, center, rx, rz, mat, thickness=0.008, start=0.10, end=math.pi - 0.10):
    points = []
    for i in range(17):
        a = start + (end - start) * i / 16
        points.append((center[0] + rx * math.cos(a), center[1], center[2] + rz * math.sin(a)))
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions, curve.resolution_u, curve.bevel_depth = "3D", 12, thickness
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for p, co in zip(spline.points, points):
        p.co = (*co, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def make_rig(weighted):
    bpy.ops.object.armature_add(location=(0, 0, 0))
    arm = bpy.context.object
    arm.name, arm.data.name = "rig", "may_in_rig"
    bpy.ops.object.mode_set(mode="EDIT")
    bones = arm.data.edit_bones
    root = bones[0]
    root.name, root.head, root.tail = "root", (0, 0, 0), (0, 0, 0.09)
    for name, pt in {"lid": (0, 0.04, 0.444), "eye_L": (-0.071, -0.171, 0.333),
                     "eye_R": (0.071, -0.171, 0.333)}.items():
        bone = bones.new(name)
        bone.head, bone.tail, bone.parent = pt, (pt[0], pt[1], pt[2] + 0.03), root
    bpy.ops.object.mode_set(mode="OBJECT")
    for obj, bone_name in weighted.items():
        obj.parent = arm
        mod = obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm
        group = obj.vertex_groups.new(name=bone_name)
        group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    bpy.ops.object.empty_add(type="ARROWS", location=(0, -0.245, 0.325))
    pov = bpy.context.object
    pov.name = "pov_eye"
    pov.rotation_euler = (math.pi / 2, 0, 0)


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0
    beige = material("Warm aged beige | #D9CBB0", BEIGE, worn=True)
    charcoal = material("Top charcoal | #4A4A4A", (0.29, 0.29, 0.29, 1))
    dark = material("Deep charcoal", CHARCOAL, 0.39)
    base = material("Dark rubber base", (0.055, 0.058, 0.061, 1), 0.72)
    screen = material("LCD dark glass", (0.018, 0.022, 0.025, 1), 0.2)
    white = material("Warm ivory eye white", WHITE, 0.26)
    brown = material("Deep brown iris", BROWN, 0.24)
    black = material("Pupil and eyelid", BLACK, 0.23)
    glint = material("Eye catchlight", (1, 0.98, 0.9, 1), 0.14)
    weighted = {}

    # Vỏ bè, bo lớn; đáy chính xác tại z=0, mặt trước nhìn -Y.
    weighted[box("body", (0, 0.034, 0.228), (0.43, 0.35, 0.414), beige, 0.065)] = "root"
    box("base_trim", (0, 0.006, 0.027), (0.416, 0.344, 0.054), base, 0.023)

    # Cụm LCD recessed, mắt lớn với tròng nhiều lớp và mí rũ.
    box("lcd_frame", (0, -0.180, 0.331), (0.247, 0.030, 0.145), dark, 0.036)
    box("lcd_screen", (0, -0.198, 0.331), (0.207, 0.009, 0.108), screen, 0.028)
    for side, x in (("L", -0.051), ("R", 0.051)):
        eye = sphere(f"eye_{side}", (x, -0.211, 0.331), (0.038, 0.017, 0.043), white)
        weighted[eye] = f"eye_{side}"
        sphere(f"iris_{side}", (x + 0.004, -0.227, 0.332), (0.020, 0.009, 0.024), brown)
        sphere(f"pupil_{side}", (x + 0.005, -0.235, 0.333), (0.010, 0.006, 0.014), black)
        sphere(f"glint_{side}", (x - 0.002, -0.241, 0.343), (0.005, 0.003, 0.006), glint)
        # Mi mắt cong rũ cắt ngang phần trên con ngươi; cung mày mệt phía trên.
        arc(f"drooping_lid_{side}", (x, -0.238, 0.344), 0.034, 0.019, black, 0.006, 0.12, 2.92)
        arc(f"tired_brow_{side}", (x, -0.221, 0.372), 0.038, 0.013, charcoal, 0.006, 0.20, 2.94)

    # Ba nút riêng có vòng đỡ và mặt tròn.
    for i, z in enumerate((0.371, 0.331, 0.291)):
        sphere(f"button_ring_{i+1}", (0.169, -0.187, z), (0.018, 0.010, 0.018), base)
        sphere(f"button_{i+1}", (0.169, -0.197, z), (0.011, 0.008, 0.011), charcoal)

    # Khoang miệng vòm; khay in nhô và hơi võng xuống giữa.
    box("mouth_recess", (0, -0.178, 0.146), (0.292, 0.035, 0.088), dark, 0.040)
    arc("arched_mouth_lip", (0, -0.198, 0.151), 0.132, 0.040, black, 0.006, 0.05, math.pi - 0.05)
    tray = box("output_tray", (0, -0.239, 0.119), (0.268, 0.137, 0.020), charcoal, 0.010)
    weighted[tray] = "root"
    # Nét võng nhẹ trên mặt khay tạo bằng đường cong mảnh.
    arc("tray_sag_detail", (0, -0.305, 0.131), 0.113, 0.010, dark, 0.002, 0.12, math.pi - 0.12)

    # Nắp than là object riêng, cùng với hai gờ bản lề phía sau.
    lid = box("lid", (0, 0.006, 0.438), (0.39, 0.304, 0.043), charcoal, 0.025)
    weighted[lid] = "lid"
    box("lid_surface", (0, -0.004, 0.461), (0.305, 0.226, 0.009), dark, 0.010)
    for x in (-0.145, 0.145):
        hinge = box("lid_hinge", (x, 0.133, 0.437), (0.045, 0.073, 0.048), dark, 0.012)
        weighted[hinge] = "lid"

    # Khe thoát gió hai bên thân.
    for z in (0.205, 0.222, 0.239):
        box("side_vent", (0.216, 0.030, z), (0.004, 0.105, 0.005), dark, 0.002)
    make_rig(weighted)
    bpy.ops.wm.save_as_mainfile(filepath=parse_output())


def parse_output():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        raise SystemExit("Dùng: blender -b --python build_may_in.py -- <đường_dẫn.blend>")
    return args[0]


build()
