"""Dựng model thô Sếp Hùng, rig Mixamo tối giản và skin từng khối."""
import math
import sys

import bpy


SKIN = (0.68, 0.39, 0.23, 1)
SHIRT = (0.91, 0.89, 0.84, 1)
TIE = (0.545, 0.118, 0.247, 1)  # #8B1E3F
DARK = (0.075, 0.061, 0.055, 1)
HAIR = (0.025, 0.022, 0.021, 1)
WHITE = (0.96, 0.94, 0.88, 1)
BROWN = (0.25, 0.105, 0.045, 1)
BLACK = (0.012, 0.010, 0.009, 1)


def material(name, color, roughness=0.55, noise=False):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color, mat.use_nodes = color, True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    if noise:
        tex = nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 34
        tex.inputs["Detail"].default_value = 2
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color = tuple(c * 0.88 for c in color[:3]) + (1,)
        ramp.color_ramp.elements[1].color = color
        links.new(tex.outputs["Fac"], ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def rounded_box(name, loc, dims, mat, bevel=0.035):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    mod = obj.modifiers.new("Soft rounded edges", "BEVEL")
    mod.width, mod.segments = bevel, 4
    obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return obj


def ellipsoid(name, loc, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    obj = bpy.context.object
    obj.name, obj.scale = name, scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def rod(name, a, b, radius, mat, bevel=0.012):
    delta = Vector(b) - Vector(a)
    obj = ellipsoid(name, (Vector(a) + Vector(b)) / 2,
                    (radius, radius, delta.length / 2 + radius * 0.4), mat)
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    return obj


def make_rig(weighted):
    bpy.ops.object.armature_add(location=(0, 0, 0))
    arm = bpy.context.object
    arm.name, arm.data.name = "Sếp Hùng | Mixamo Rig", "sep_hung_rig"
    bpy.ops.object.mode_set(mode="EDIT")
    for bone in list(arm.data.edit_bones):
        arm.data.edit_bones.remove(bone)
    bones = arm.data.edit_bones
    specs = {
        "mixamorig:Hips": ((0, 0, 0.91), (0, 0, 1.04), None),
        "mixamorig:Spine": ((0, 0, 1.00), (0, 0, 1.16), "mixamorig:Hips"),
        "mixamorig:Spine1": ((0, 0, 1.16), (0, 0, 1.31), "mixamorig:Spine"),
        "mixamorig:Spine2": ((0, 0, 1.31), (0, 0, 1.43), "mixamorig:Spine1"),
        "mixamorig:Neck": ((0, 0, 1.43), (0, 0, 1.52), "mixamorig:Spine2"),
        "mixamorig:Head": ((0, 0, 1.52), (0, 0, 1.68), "mixamorig:Neck"),
    }
    for side, sign in (("Left", -1), ("Right", 1)):
        specs.update({
            f"mixamorig:{side}Shoulder": ((sign*.16, 0, 1.37), (sign*.27, 0, 1.37), "mixamorig:Spine2"),
            f"mixamorig:{side}Arm": ((sign*.27, 0, 1.37), (sign*.34, 0, 1.17), f"mixamorig:{side}Shoulder"),
            f"mixamorig:{side}ForeArm": ((sign*.34, 0, 1.17), (sign*.36, -.005, .98), f"mixamorig:{side}Arm"),
            f"mixamorig:{side}Hand": ((sign*.36, -.005, .98), (sign*.36, -.015, .90), f"mixamorig:{side}ForeArm"),
            f"mixamorig:{side}UpLeg": ((sign*.12, 0, .91), (sign*.12, 0, .52), "mixamorig:Hips"),
            f"mixamorig:{side}Leg": ((sign*.12, 0, .52), (sign*.12, -.015, .14), f"mixamorig:{side}UpLeg"),
            f"mixamorig:{side}Foot": ((sign*.12, -.015, .14), (sign*.12, -.14, .06), f"mixamorig:{side}Leg"),
        })
    for name, (head, tail, parent) in specs.items():
        bone = bones.new(name)
        bone.head, bone.tail = head, tail
        if parent:
            bone.parent = bones[parent]
    bpy.ops.object.mode_set(mode="OBJECT")
    for obj, bone_name in weighted.items():
        obj.parent = arm
        mod = obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm
        group = obj.vertex_groups.new(name=bone_name)
        group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0
    skin = material("Warm Vietnamese skin", SKIN, .48, True)
    shirt = material("Ivory white shirt", SHIRT, .72, True)
    tie = material("Wine red | #8B1E3F", TIE, .42)
    pants = material("Charcoal trousers", DARK, .68, True)
    hair = material("Slick black hair", HAIR, .3)
    glasses = material("Dark bronze glasses", (.12, .085, .055, 1), .28)
    eye_white = material("Eye white", WHITE, .28)
    iris = material("Brown iris", BROWN, .25)
    pupil = material("Black pupil", BLACK, .18)
    glint = material("Eye glint", (1, .98, .9, 1), .12)
    weighted = {}

    # Thân người đứng cứng, bàn chân tại z=0; mặt hướng -Y.
    weighted[rounded_box("trousers_hips", (0, .012, .91), (.39, .30, .31), pants, .09)] = "mixamorig:Hips"
    weighted[rounded_box("shirt_torso", (0, .006, 1.26), (.48, .30, .52), shirt, .09)] = "mixamorig:Spine2"
    shoe_mat = material("Polished dark shoes", DARK, .32)
    weighted[ellipsoid("neck", (0, -.002, 1.51), (.105, .105, .14), skin)] = "mixamorig:Neck"
    weighted[ellipsoid("oversized_head", (0, -.012, 1.665), (.235, .205, .255), skin)] = "mixamorig:Head"
    weighted[ellipsoid("slicked_hair_cap", (0, .012, 1.795), (.24, .205, .13), hair)] = "mixamorig:Head"
    # Tóc chải ngược tạo gờ khối hướng ra sau.
    for i in range(5):
        weighted[ellipsoid(f"hair_sweep_{i+1}", (-.14 + i*.07, .035, 1.84), (.022, .13, .035), hair)] = "mixamorig:Head"
    weighted[ellipsoid("left_ear", (-.235, -.008, 1.66), (.045, .055, .075), skin)] = "mixamorig:Head"
    weighted[ellipsoid("right_ear", (.235, -.008, 1.66), (.045, .055, .075), skin)] = "mixamorig:Head"
    for side, x in (("L", -.083), ("R", .083)):
        weighted[ellipsoid(f"eye_white_{side}", (x, -.195, 1.70), (.052, .021, .041), eye_white)] = "mixamorig:Head"
        ellipsoid(f"iris_{side}", (x, -.215, 1.70), (.022, .009, .024), iris)
        ellipsoid(f"pupil_{side}", (x, -.222, 1.70), (.011, .006, .014), pupil)
        ellipsoid(f"glint_{side}", (x-.006, -.227, 1.711), (.005, .003, .006), glint)
        # Gọng kính tròn dựng bằng torus, trục của vòng quay về phía trước.
        bpy.ops.mesh.primitive_torus_add(major_radius=.057, minor_radius=.006, major_segments=32,
                                         minor_segments=8, location=(x, -.209, 1.70),
                                         rotation=(math.pi/2, 0, 0))
        frame = bpy.context.object
        frame.name = f"round_glasses_{side}"
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        frame.data.materials.append(glasses)
        for f in frame.data.polygons:
            f.use_smooth = True
        rod(f"brow_{side}", (x-.043, -.19, 1.755), (x+.043, -.19, 1.755), .010, hair)
    rod("glasses_bridge", (-.027, -.21, 1.70), (.027, -.21, 1.70), .006, glasses)
    # Cà vạt hai mảnh bo mềm.
    weighted[rounded_box("tie_knot", (0, -.163, 1.435), (.075, .035, .08), tie, .018)] = "mixamorig:Spine2"
    weighted[rounded_box("tie_body", (0, -.17, 1.29), (.095, .035, .24), tie, .025)] = "mixamorig:Spine2"
    # Cổ áo, túi ngực và thắt lưng.
    for sign in (-1, 1):
        weighted[rounded_box(f"shirt_collar_{sign}", (sign*.055, -.16, 1.46), (.11, .05, .095), shirt, .018)] = "mixamorig:Spine2"
    weighted[rounded_box("shirt_pocket", (.145, -.153, 1.32), (.105, .018, .115), shirt, .012)] = "mixamorig:Spine2"
    weighted[rounded_box("belt", (0, -.004, 1.00), (.405, .31, .055), glasses, .018)] = "mixamorig:Hips"
    weighted[rounded_box("belt_buckle", (0, -.166, 1.00), (.07, .015, .043), tie, .008)] = "mixamorig:Hips"

    # Chân, tay áo, bàn tay và giày là từng khối riêng, mỗi khối có nhóm xương.
    for side, sign in (("Left", -1), ("Right", 1)):
        x = sign*.12
        weighted[rounded_box(f"{side.lower()}_thigh", (x, .008, .70), (.17, .20, .43), pants, .07)] = f"mixamorig:{side}UpLeg"
        weighted[rounded_box(f"{side.lower()}_shin", (x, -.006, .34), (.145, .17, .36), pants, .06)] = f"mixamorig:{side}Leg"
        weighted[ellipsoid(f"{side.lower()}_shoe", (x, -.065, .095), (.09, .18, .085), shoe_mat)] = f"mixamorig:{side}Foot"
        weighted[ellipsoid(f"{side.lower()}_shoulder", (sign*.245, 0, 1.39), (.13, .15, .14), shirt)] = f"mixamorig:{side}Shoulder"
        weighted[rod(f"{side.lower()}_upper_sleeve", (sign*.27, 0, 1.36), (sign*.34, -.002, 1.17), .083, shirt)] = f"mixamorig:{side}Arm"
        weighted[rod(f"{side.lower()}_fore_sleeve", (sign*.34, -.002, 1.17), (sign*.36, -.008, .98), .068, shirt)] = f"mixamorig:{side}ForeArm"
        weighted[ellipsoid(f"{side.lower()}_hand", (sign*.36, -.012, .92), (.065, .07, .095), skin)] = f"mixamorig:{side}Hand"
        weighted[rounded_box(f"{side.lower()}_cuff", (sign*.36, -.008, 1.00), (.145, .15, .055), shirt, .018)] = f"mixamorig:{side}ForeArm"

    make_rig(weighted)
    bpy.ops.object.empty_add(type="ARROWS", location=(0, -.235, 1.70))
    pov = bpy.context.object
    pov.name = "pov_eye"
    pov.rotation_euler = (math.pi/2, 0, 0)
    bpy.ops.wm.save_as_mainfile(filepath=parse_output())


def parse_output():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        raise SystemExit("Dùng: blender -b --python build_sep_hung.py -- <đường_dẫn.blend>")
    return args[0]


from mathutils import Vector

build()
