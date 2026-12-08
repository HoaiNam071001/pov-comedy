# Tạo hình nhân vật

Quy trình đã chạy cho 4 nhân vật GĐ 1 (Máy in già, Sếp Hùng, Minh, Ghế xoay). Dự án làm 2D – không dựng 3D (xem `decisions.md`).

## Các bước

1. **Hồ sơ**: `data/characters/<id>.json` – `prompt`, `colors`, `personality`, nhân hoá (đồ vật: mắt ở đâu, miệng ở đâu).
2. **Character sheet** bằng Codex (cách gọi ở `docs/07-tao-hinh-chat-luong-cao.md`): lưới 4×2 – hàng trên 4 góc nhìn (trước, 3/4, hông, sau), hàng dưới 4 biểu cảm; nền xám phẳng, không chữ. Lưu `media/images/characters/<id>_sheet_v1.png`. Người dùng duyệt bằng mắt.
3. **Tách nền**:
   ```bash
   python tools/images/cut_sheet.py <id>     # cần: pip install "rembg[cpu]" pillow numpy
   ```
   Ra `media/images/characters/<id>/<id>_<front|three_quarter|side|back|expr_1..4>.png`, PNG trong suốt.
4. **Đặt tên + ghi hồ sơ**: đổi `expr_N` → tên cảm xúc (`tired`, `shocked`…) + hậu tố `_v1`; điền `media.views` và `media.expressions` trong hồ sơ.
5. **Kiểm**: `node scripts/validate.mjs --media` (không báo thiếu file của nhân vật).

## Xem file media

```bash
node tools/media-browser/server.mjs      # rồi mở http://127.0.0.1:4173
```

Tab **Media**: duyệt `media/`, xem ảnh / video / âm thanh. Tab **Kế hoạch**: tiến độ từng giai đoạn từ `docs/02-lo-trinh.md` và việc chờ thử tay từ `docs/tasks/checks.md`. Chỉ nghe localhost.

## Phong cách

Một câu dùng cho mọi nhân vật (khớp `data/world.json` → `style`): hoạt hình chi tiết, màu ấm, ánh sáng mềm, đồ vật nhân hoá có mắt và miệng đơn giản. Chuẩn là sheet **Máy in già**; nhân vật mới phải đặt cạnh vẫn cùng phong cách.

## Đạt khi

- [ ] Nhìn 4 góc vẫn nhận ra cùng một nhân vật
- [ ] Mắt / miệng đúng quy tắc nhân hoá trong hồ sơ (với đồ vật)
- [ ] Đặt cạnh nhân vật khác vẫn cùng phong cách
- [ ] File đúng tên trong `media/`, JSON đã cập nhật, validate sạch
