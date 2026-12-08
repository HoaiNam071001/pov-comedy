---
name: add-scenario
description: Thêm một tình huống mới (vd "làm tình huống tăng ca 23h", "tập ngã tư giờ cao điểm") cùng các video POV của nó. Timeline gốc trước, kịch bản từng POV sau, dữ liệu đủ để web và video dùng chung.
---

# Thêm tình huống

Mẫu: `data/scenarios/sang-thu-hai.json` + `data/videos/sang-thu-hai_pov-*.json`.

## 1. Timeline gốc (trước mọi kịch bản)

- [ ] id `<ten-tinh-huong>` không dấu. `location` có trong `data/locations/`, `timeSlot` có trong `data/world.json`.
- [ ] `start`, `end` dạng `HH:MM`; `timeline[]` mỗi mốc `{ time, event, who[] }`, sắp theo thời gian, `who` chỉ chứa id có trong `characters[]`.
- [ ] Mọi POV bám **cùng một timeline** – không POV nào được thêm sự kiện mâu thuẫn. Sự kiện chỉ một POV thấy vẫn ghi vào timeline (để web tua đúng).
- [ ] `node scripts/validate.mjs` sạch.

## 2. Kịch bản từng POV

- [ ] Mỗi POV một file `stories/<id>/pov-<nhan-vat>.md`: độc thoại theo mốc thời gian, **một twist mà POV khác không biết** (dùng `secret` của nhân vật).
- [ ] Đọc chéo các POV: cùng sự kiện, khác cách hiểu – nhưng không trái timeline.
- [ ] Thoại cho web: GĐ 4+ đưa vào dữ liệu `lines[]` theo mốc (không hard-code trong code).

## 3. Bản ghi video

- [ ] `data/videos/<id>_pov-<nhan-vat>.json` cho mỗi POV: `scenario`, `pov`, `status: planned`, `file`, `thumbnail`, `subtitles` (khoá `media://`), `cameos[]` (nhân vật khác xuất hiện ở giây thứ mấy).
- [ ] POV phải nằm trong `characters[]` của tình huống (validate cảnh báo nếu lệch).

## 4. Sản xuất

Theo `docs/03-quy-trinh-san-xuat.md` (8 bước, 3 cổng duyệt). Cập nhật `status` khi qua từng chặng; đăng xong điền `youtubeId`, `status: published`, `production.costUsd`.

## Xong

`node scripts/validate.mjs`, `node scripts/check-docs.mjs`, rồi `wrap-up` (commit `data: thêm tình huống <tên>`).
