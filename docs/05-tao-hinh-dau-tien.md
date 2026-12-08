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
