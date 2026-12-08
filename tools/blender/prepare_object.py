"""Chuẩn hoá model thô (Meshy / Tripo ra .glb) của ĐỒ VẬT thành .blend đúng quy ước asset.

Chạy:
  blender -b --python tools/blender/prepare_object.py -- <vao.glb> <ra.blend> [chieu_cao_m]

Làm: nhập glb → gộp mesh → đặt cao `chieu_cao_m` (mặc định 0.45) → gốc ở giữa chân →
Apply transforms → thêm armature (root, lid, eye_L, eye_R) + empty `pov_eye` → lưu .blend.
Vị trí bone / pov_eye chỉ là điểm xuất phát (suy từ hộp bao: mặt trước, 70% chiều cao) –
người dùng kéo lại cho đúng trong Blender, rồi chạy check_asset.py.
Không có shape keys: tạo bằng tay (docs/07), đặt đúng tên chuẩn.
"""
import sys

import bpy
from mathutils import Vector


def parse_args():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(a) < 2:
        print("Dùng: ... -- <vao.glb> <ra.blend> [chieu_cao_m]")
        sys.exit(2)
    return a[0], a[1], float(a[2]) if len(a) > 2 else 0.45


def import_and_join(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if not meshes:
        print("✗ File không có mesh")
        sys.exit(1)
    bpy.ops.object.select_all(action="DESELECT")
    for o in meshes:
        o.parent = None  # bỏ cha (empty của glTF) để Apply không lệch
        o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    if len(meshes) > 1:
        bpy.ops.object.join()
    obj = bpy.context.view_layer.objects.active
    for o in [o for o in bpy.context.scene.objects if o.type == "EMPTY"]:
        bpy.data.objects.remove(o)
    obj.name = "body"
    return obj


def normalize(obj, height):
    # Cao đúng `height` mét, đáy z=0, tâm X/Y = 0 (giữa hai chân), rồi Apply
    dims = obj.dimensions
    s = height / dims.z
    obj.scale = (s, s, s)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2
    cy = (min(p.y for p in pts) + max(p.y for p in pts)) / 2
    obj.location -= Vector((cx, cy, min(p.z for p in pts)))  # dịch từ vị trí hiện tại, không đặt tuyệt đối
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)


def add_rig(obj, height):
    d = obj.dimensions
    front = -d.y / 2  # mặt trước nhìn về -Y trong Blender (= +Z khi xuất glb)
    bpy.ops.object.armature_add(location=(0, 0, 0))
    arm = bpy.context.object
    arm.name = "rig"
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    eb[0].name, eb[0].head, eb[0].tail = "root", (0, 0, 0), (0, 0, 0.05)
    spots = {  # tên: (x, y, z) – điểm xuất phát
        "lid": (0, 0, height * 0.95),
        "eye_L": (-d.x * 0.15, front, height * 0.7),
        "eye_R": (d.x * 0.15, front, height * 0.7),
    }
    for name, (x, y, z) in spots.items():
        b = eb.new(name)
        b.head, b.tail, b.parent = (x, y, z), (x, y, z + 0.03), eb["root"]
    bpy.ops.object.mode_set(mode="OBJECT")
    # Gắn mesh vào xương gốc để xuất glb có skin; trọng số bộ phận động chỉnh tay
    obj.parent = arm
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    vg = obj.vertex_groups.new(name="root")
    vg.add(range(len(obj.data.vertices)), 1.0, "REPLACE")
    bpy.ops.object.empty_add(type="ARROWS", location=(0, front, height * 0.7))
    pov = bpy.context.object
    pov.name = "pov_eye"
    pov.rotation_euler = (1.5708, 0, 0)  # trục Y của empty nhìn ra trước


def main():
    src, dst, height = parse_args()
    obj = import_and_join(src)
    normalize(obj, height)
    add_rig(obj, height)
    bpy.ops.wm.save_as_mainfile(filepath=dst)
    print(f"✓ Đã lưu {dst} – kéo bone lid / eye_L / eye_R và pov_eye cho đúng, rồi chạy check_asset.py")


main()
