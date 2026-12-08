# Tạo hình nhân vật đầu tiên

Bắt đầu với **Máy in già** (`may-in-01`): hình khối đơn giản, dễ ra 3D đẹp nhất. Sau đó lặp lại cho Sếp Hùng và Minh.

## Các bước

1. **Chốt phong cách chung** – một câu dùng cho mọi nhân vật (khớp `data/world.json` → `style`):
   ```
   stylized 3D cartoon, low-poly, soft warm lighting, clean white background
   ```
2. **Viết prompt concept** từ hồ sơ `data/characters/<id>.json` + câu phong cách.
3. **Tạo 4–8 phương án** bằng công cụ AI ảnh (ChatGPT, Gemini, Midjourney… — dùng gói có quyền thương mại). Chọn 1, chỉnh tiếp bằng lệnh sửa ảnh nếu cần.
4. **Làm character sheet** – đưa ảnh đã chọn vào, dùng prompt sheet bên dưới. Đây là **bản chốt**.
5. **Lưu & ghi lại**
   - `media/images/characters/<id>_concept_v1.png`
   - `media/images/characters/<id>_sheet_v1.png`
   - Cập nhật `prompt` cuối cùng vào `data/characters/<id>.json`
   - Chạy `node scripts/validate.mjs`
6. **Ra 3D (tuỳ chọn)** – đưa mặt trước (hoặc nhiều góc) vào Meshy / Tripo → tải `.glb` → `media/models/characters/<id>_raw_v1.glb` → mở thử trong Blender.

## Từ sheet đến model dùng được (đồ vật, vd Máy in già)

1. **Ảnh → 3D (người dùng làm trên web):** đưa mặt trước của sheet (cắt từ `<id>_sheet_v1.png`) vào Meshy / Tripo / Hunyuan3D, tải `.glb` → `media/models/characters/<id>_raw_v1.glb`.
2. **Chuẩn hoá (script):**
   ```bash
   blender -b --python tools/blender/prepare_object.py -- media/models/characters/<id>_raw_v1.glb media/models/characters/<id>_v1.blend 0.45
   ```
   Script đặt chiều cao (mét), gốc ở chân, Apply transforms, thêm armature (`root`, `lid`, `eye_L`, `eye_R`) và empty `pov_eye`.
3. **Chỉnh tay trong Blender:** kéo bone `lid` / `eye_*` và `pov_eye` về đúng chỗ; sửa lưới, vật liệu, tạo shape keys (tên chuẩn ở `CLAUDE.md`).
4. **Kiểm:** `blender -b <id>_v1.blend --python tools/blender/check_asset.py -- object` → phải "✓ Đạt quy ước asset".
5. Xuất `<id>_v1_hi.glb` (render) và bản web (gltf-transform) – xem `docs/07-tao-hinh-chat-luong-cao.md`.

Người (Sếp Hùng, Minh) dùng Mixamo để rig (xương `mixamorig:*`), chưa có script chuẩn hoá riêng.

## Xem file media và mở bằng Blender

```bash
node tools/media-browser/server.mjs      # rồi mở http://127.0.0.1:4173
```

Tab **Media**: duyệt `media/`, xem ảnh / video / âm thanh, bấm **Mở bằng Blender** cho `.blend` / `.glb`. Tab **Kế hoạch**: tiến độ từng giai đoạn từ `docs/02-lo-trinh.md` và việc chờ thử tay từ `docs/tasks/checks.md`. Chỉ nghe localhost.

## Prompt mẫu

### Máy in già (`may-in-01`)
Concept:
```
old beige office printer, two round tired eyes on the LCD display, paper-tray as a mouth, slightly dented, stylized 3D cartoon, low-poly, soft warm lighting, clean white background
```

### Sếp Hùng (`sep-hung`)
Concept:
```
middle-aged Vietnamese office manager, slicked-back hair, white shirt with dark red tie, round glasses, stern face hiding nervousness, full body, stylized 3D cartoon, low-poly, soft warm lighting, clean white background
```

### Minh (`minh-nhan-vien`)
Concept:
```
young Vietnamese office worker, messy hair, oversized blue shirt, company lanyard, sleepy but friendly face, full body, stylized 3D cartoon, low-poly, soft warm lighting, clean white background
```

### Character sheet (dùng chung, kèm ảnh concept đã chọn)
```
same character as the reference image, character turnaround sheet: front, side, back and 3/4 view, plus 6 facial expressions (happy, angry, surprised, bored, scared, smug), neutral pose, white background, consistent proportions and colors, stylized 3D cartoon, low-poly
```

## Tạo hình đạt khi

- [ ] Nhìn 4 góc vẫn nhận ra cùng một nhân vật
- [ ] Mắt / miệng đúng quy tắc nhân hoá trong hồ sơ (với đồ vật)
- [ ] Đặt cạnh nhân vật thứ hai vẫn cùng phong cách
- [ ] File đã lưu đúng tên trong `media/`, JSON đã cập nhật, validate sạch
