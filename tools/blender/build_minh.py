"""Dựng bản khối thô cho Minh, nhân viên văn phòng."""
import math
import sys

import bpy


BLUE = (0.231, 0.435, 0.714, 1.0)  # #3B6FB6
YELLOW = (0.949, 0.757, 0.306, 1.0)  # #F2C14E
SKIN = (0.72, 0.405, 0.235, 1.0)
HAIR = (0.025, 0.020, 0.024, 1.0)
PANTS = (0.105, 0.095, 0.090, 1.0)
SHOE = (0.045, 0.048, 0.055, 1.0)
WHITE = (0.94, 0.91, 0.83, 1.0)
BROWN = (0.24, 0.105, 0.045, 1.0)
BLACK = (0.012, 0.010, 0.012, 1.0)


def material(name, color, roughness=0.55, textured=False):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    if textured:
        noise = nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 42
        noise.inputs["Detail"].default_value = 2
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.27
        ramp.color_ramp.elements[0].color = tuple(c * 0.88 for c in color[:3]) + (1,)
        ramp.color_ramp.elements[1].position = 0.76
        ramp.color_ramp.elements[1].color = color
        links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.055
        bump.inputs["Distance"].default_value = 0.003
        links.new(noise.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def rounded(name, loc, dims, mat, bevel=0.025):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    mod = obj.modifiers.new("Soft rounded edges", "BEVEL")
    mod.width, mod.segments = min(bevel, min(dims) * 0.45), 4
    obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return obj


def ellipsoid(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def strap(name, points, mat, width=0.012):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions, curve.bevel_depth, curve.bevel_resolution = "3D", width, 3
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
    arm.name, arm.data.name = "rig", "minh_mixamo_rig"
    bpy.ops.object.mode_set(mode="EDIT")
    bones = arm.data.edit_bones
    bones.remove(bones[0])
    specs = {
        "mixamorig:Hips": ((0, 0, 0.88), (0, 0, 1.02), None),
        "mixamorig:Spine": ((0, 0, 1.02), (0, 0, 1.17), "mixamorig:Hips"),
        "mixamorig:Spine1": ((0, 0, 1.17), (0, 0, 1.30), "mixamorig:Spine"),
        "mixamorig:Spine2": ((0, 0, 1.30), (0, 0, 1.40), "mixamorig:Spine1"),
        "mixamorig:Neck": ((0, 0, 1.40), (0, 0, 1.48), "mixamorig:Spine2"),
        "mixamorig:Head": ((0, 0, 1.48), (0, 0, 1.64), "mixamorig:Neck"),
    }
    for side, x in (("Left", -1), ("Right", 1)):
        s = x * 0.16
        specs.update({
            f"mixamorig:{side}Shoulder": ((s * .72, 0, 1.34), (s, 0, 1.32), "mixamorig:Spine2"),
            f"mixamorig:{side}Arm": ((s, 0, 1.32), (x * .27, 0, 1.13), f"mixamorig:{side}Shoulder"),
            f"mixamorig:{side}ForeArm": ((x * .27, 0, 1.13), (x * .28, 0, .94), f"mixamorig:{side}Arm"),
            f"mixamorig:{side}Hand": ((x * .28, 0, .94), (x * .28, 0, .88), f"mixamorig:{side}ForeArm"),
            f"mixamorig:{side}UpLeg": ((x * .085, 0, .91), (x * .09, 0, .52), "mixamorig:Hips"),
            f"mixamorig:{side}Leg": ((x * .09, 0, .52), (x * .09, -.005, .12), f"mixamorig:{side}UpLeg"),
            f"mixamorig:{side}Foot": ((x * .09, -.005, .12), (x * .09, -.12, .07), f"mixamorig:{side}Leg"),
        })
    for name, (head, tail, parent) in specs.items():
        bone = bones.new(name)
        bone.head, bone.tail = head, tail
        if parent:
            bone.parent = bones[parent]
            bone.use_connect = (bone.head - bone.parent.tail).length < 0.002
    bpy.ops.object.mode_set(mode="OBJECT")
    for obj, bone_name in weighted.items():
        obj.parent = arm
        modifier = obj.modifiers.new("Armature", "ARMATURE")
        modifier.object = arm
        group = obj.vertex_groups.new(name=bone_name)
        group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    bpy.ops.object.empty_add(type="ARROWS", location=(0, -0.24, 1.53))
    pov = bpy.context.object
    pov.name = "pov_eye"
    pov.rotation_euler = (math.pi / 2, 0, 0)


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0
    blue = material("Office blue | #3B6FB6", BLUE, textured=True)
    gold = material("Badge yellow | #F2C14E", YELLOW)
    skin = material("Warm skin", SKIN, 0.48)
    hair = material("Messy dark hair", HAIR)
    pants = material("Charcoal trousers", PANTS, textured=True)
    shoes = material("Dark sneakers", SHOE)
    white = material("Eye white", WHITE, 0.25)
    brown = material("Brown iris", BROWN, 0.22)
    black = material("Pupil", BLACK, 0.2)
    glint = material("Eye catchlight", (1, 0.98, 0.9, 1), 0.12)
    badge_white = material("Badge ivory", WHITE, 0.3)
    weighted = {}

    # Thân cao 1.65 m; dáng hơi xuề xòa, áo rộng phủ hông.
    weighted[rounded("shirt_torso", (0, 0, 1.245), (.48, .27, .42), blue, .075)] = "mixamorig:Spine1"
    rounded("shirt_hem", (0, -.002, 1.055), (.49, .28, .075), blue, .027)
    weighted[rounded("trousers_hips", (0, .005, .91), (.35, .24, .20), pants, .045)] = "mixamorig:Hips"
    for side, x in (("L", -.09), ("R", .09)):
        weighted[rounded(f"trouser_leg_{side}", (x, .005, .53), (.135, .205, .68), pants, .055)] = f"mixamorig:{'Left' if side == 'L' else 'Right'}Leg"
        weighted[rounded(f"sneaker_{side}", (x, -.075, .060), (.15, .29, .12), shoes, .04)] = f"mixamorig:{'Left' if side == 'L' else 'Right'}Foot"
        rounded(f"shirt_sleeve_{side}", (x * 2.03, 0, 1.215), (.15, .235, .34), blue, .065)
        weighted[ellipsoid(f"hand_{side}", (x * 2.35, -.005, .925), (.055, .065, .075), skin)] = f"mixamorig:{'Left' if side == 'L' else 'Right'}Hand"
    # Áo sơ mi rộng, tay rũ và cổ áo.
    for side, x in (("L", -.245), ("R", .245)):
        weighted[ellipsoid(f"forearm_{side}", (x * 1.06, -.002, 1.055), (.065, .083, .145), skin)] = f"mixamorig:{'Left' if side == 'L' else 'Right'}ForeArm"
        ellipsoid(f"collar_{side}", (x * .33, -.154, 1.425), (.075, .022, .095), blue)
    weighted[ellipsoid("neck", (0, .002, 1.455), (.085, .085, .12), skin)] = "mixamorig:Neck"
    weighted[ellipsoid("head", (0, -.003, 1.535), (.205, .178, .205), skin)] = "mixamorig:Head"
    # Tai, tóc thành nhiều lọn khối bo, tạo silhouette rối.
    for side, x in (("L", -.202), ("R", .202)):
        ellipsoid(f"ear_{side}", (x, -.002, 1.52), (.045, .055, .065), skin)
    ellipsoid("hair_cap", (0, .018, 1.69), (.213, .18, .105), hair)
    for i, (x, y, z, sx, sy, sz) in enumerate((
        (-.15, -.005, 1.72, .075, .095, .075), (-.075, .015, 1.755, .09, .09, .085),
        (.02, .02, 1.74, .10, .10, .07), (.12, .01, 1.755, .09, .09, .08),
        (.18, .0, 1.70, .06, .08, .07), (-.03, -.13, 1.68, .075, .055, .09),
        (.085, -.12, 1.67, .07, .05, .08), (-.16, -.09, 1.675, .06, .06, .07),
    )):
        ellipsoid(f"hair_tuft_{i+1}", (x, y, z), (sx, sy, sz), hair)

    # Mắt nhìn ra trước (-Y): lòng trắng, tròng nâu, đồng tử và hai điểm sáng.
    for side, x in (("L", -.078), ("R", .078)):
        ellipsoid(f"eye_white_{side}", (x, -.163, 1.55), (.052, .025, .047), white)
        ellipsoid(f"iris_{side}", (x + .004, -.185, 1.548), (.025, .012, .028), brown)
        ellipsoid(f"pupil_{side}", (x + .005, -.195, 1.548), (.013, .007, .018), black)
        ellipsoid(f"glint_{side}", (x - .004, -.202, 1.562), (.006, .004, .007), glint)
        # Mí trên hơi rũ tạo vẻ ngái ngủ; lông mày thân thiện.
        ellipsoid(f"sleepy_lid_{side}", (x, -.178, 1.58), (.052, .014, .013), skin)
        ellipsoid(f"brow_{side}", (x, -.158, 1.612), (.058, .018, .013), hair)
    ellipsoid("nose", (0, -.182, 1.505), (.035, .035, .032), skin)
    # Miệng cười nhẹ bằng cung cong bo tròn.
    strap("friendly_smile", [(-.045, -.174, 1.475), (-.022, -.183, 1.466), (0, -.186, 1.464),
                             (.022, -.183, 1.466), (.045, -.174, 1.475)], hair, .005)

    # Dây đeo vàng chạy quanh cổ và mặt trước áo, thẻ hình chữ nhật riêng.
    strap("lanyard_left", [(-.065, -.094, 1.43), (-.09, -.151, 1.34), (-.07, -.158, 1.22),
                           (-.025, -.157, 1.12)], gold, .011)
    strap("lanyard_right", [(.065, -.094, 1.43), (.09, -.151, 1.34), (.07, -.158, 1.22),
                            (.025, -.157, 1.12)], gold, .011)
    rounded("id_badge", (0, -.165, 1.105), (.075, .018, .105), gold, .012)
    rounded("badge_face", (0, -.176, 1.105), (.057, .006, .078), badge_white, .008)

    make_rig(weighted)
    bpy.ops.wm.save_as_mainfile(filepath=parse_output())


def parse_output():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        raise SystemExit("Dùng: blender -b --python build_minh.py -- <đường_dẫn.blend>")
    return args[0]


build()
