# Quy trình sản xuất một tập

Video 2D kiểu motion-comic: ảnh nhân vật tách từ character sheet + phông nền, chuyển động bằng pan / zoom / đổi biểu cảm, có lồng tiếng. *(Cách dựng cụ thể chốt ở GĐ 3 – xem `decisions.md` mục "Chờ chốt".)*

1. **Tình huống** – mô tả sự việc chung trong 3–5 câu + dòng thời gian các mốc chính (để các POV khớp nhau).
2. **Kịch bản POV** – mỗi POV một file trong `stories/<tinh-huong>/pov-<nhan-vat>.md`: thoại, suy nghĩ, twist.
3. **Storyboard** – liệt kê shot: khung hình (nhân vật nào, góc nào, biểu cảm nào, phông nào), hành động, thoại, thời lượng (3–8s/shot). Dùng ảnh trong `media.views` / `media.expressions`.
4. **Chuẩn bị ảnh** – thiếu góc / biểu cảm / phông nền thì sinh thêm bằng Codex theo phong cách sheet, tách nền bằng `tools/images/cut_sheet.py`, ghi vào hồ sơ.
5. **Lồng tiếng** – giọng cố định theo hồ sơ nhân vật; lip-sync đơn giản (đổi ảnh miệng mở / đóng) nếu cần.
6. **Dựng** – ghép shot, pan / zoom, nhạc, SFX, phụ đề.
7. **QC nhân vật** – so với character sheet; shot nào lệch thì làm lại.
8. **Đăng** – tiêu đề theo mẫu `<Tình huống> – POV: <Nhân vật>`, gắn nhãn AI nếu dùng ảnh / giọng AI, thêm vào playlist tình huống.
9. **Ghi chỉ số** – lượt xem, tỉ lệ xem hết, chi phí của tập.

## Quy ước đặt tên

```
ep<số>_<tinh-huong>_pov-<nhan-vat>_v<phien-ban>.mp4
<nhan-vat>_<goc|bieu-cam>_v<phien-ban>.png
```
