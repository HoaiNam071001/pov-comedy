"""Kiểm quy ước asset 3D (CLAUDE.md › Quy tắc asset 3D) cho một file .blend.

Chạy:  blender -b <id>_v1.blend --python tools/blender/check_asset.py -- <person|object>
Thoát mã 1 nếu có lỗi (CI / script gọi được). Chỉ đọc, không sửa file.
"""
import sys

import bpy
from mathutils import Vector

# Shape keys cố định – thiếu thì bỏ, không đặt tên khác
SHAPE_KEYS = {"eyes_blink", "eyes_squint", "eyes_wide", "mouth_open",
              "mouth_smile", "mouth_frown", "brow_angry", "brow_sad"}
EPS = 1e-3


def kind_from_args():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return args[0] if args and args[0] in ("person", "object") else None


def check(kind):
    errors, warnings = [], []
    scene = bpy.context.scene

    # Đơn vị: 1 = 1 mét
    if scene.unit_settings.system != "METRIC" or abs(scene.unit_settings.scale_length - 1.0) > EPS:
        errors.append("Đơn vị phải là METRIC, scale 1.0 (1 = 1 mét)")

    meshes = [o for o in scene.objects if o.type == "MESH"]
    if not meshes:
        errors.append("Không có mesh nào")

    # Đã Apply transforms
    for o in meshes:
        if any(abs(s - 1.0) > EPS for s in o.scale) or any(abs(r) > EPS for r in o.rotation_euler):
            errors.append(f"'{o.name}' chưa Apply scale/rotation")

    # Gốc toạ độ ở chân: đáy cao ≈ 0, tâm X/Y ≈ 0 (Blender: Z lên, nhìn -Y → xuất glb thành Y lên, +Z)
    if meshes:
        pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
        low = min(p.z for p in pts)
        cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2
        cy = (min(p.y for p in pts) + max(p.y for p in pts)) / 2
        if abs(low) > 0.02:
            errors.append(f"Gốc phải ở chân: đáy đang ở z={low:.3f} m")
        if abs(cx) > 0.05 or abs(cy) > 0.05:
            warnings.append(f"Tâm X/Y lệch gốc ({cx:.2f}, {cy:.2f}) – gốc nên ở giữa hai bàn chân")

    # Xương
    arms = [o for o in scene.objects if o.type == "ARMATURE"]
    if not arms:
        errors.append("Thiếu armature")
    for a in arms:
        names = {b.name for b in a.data.bones}
        if kind == "person" and "mixamorig:Hips" not in names:
            errors.append("Người: xương phải theo tên Mixamo (thiếu mixamorig:Hips)")
        if kind == "object" and "root" not in names:
            errors.append("Đồ vật: thiếu bone 'root'")

    # Shape keys
    for o in meshes:
        keys = o.data.shape_keys
        if not keys:
            continue
        for k in keys.key_blocks:
            if k.name != "Basis" and k.name not in SHAPE_KEYS:
                errors.append(f"Shape key '{k.name}' trên '{o.name}' không nằm trong danh sách chuẩn")

    # Điểm mắt POV
    pov = scene.objects.get("pov_eye")
    if pov is None or pov.type != "EMPTY":
        errors.append("Thiếu empty 'pov_eye'")

    return errors, warnings


def main():
    kind = kind_from_args()
    if kind is None:
        print("Dùng: ... --python check_asset.py -- <person|object>")
        sys.exit(2)
    errors, warnings = check(kind)
    for w in warnings:
        print(f"⚠  {w}")
    for e in errors:
        print(f"✗  {e}")
    print("✓ Đạt quy ước asset" if not errors else f"{len(errors)} lỗi")
    sys.exit(1 if errors else 0)


main()
