---
name: add-character
description: Thêm một nhân vật hoặc đồ vật mới (vd "thêm cái quạt", "thêm nhân vật chị lao công") hoặc thêm trường cho nhân vật. Đủ mọi chỗ: dữ liệu, media, asset 3D, giọng, tình huống, web – theo thứ tự.
---

# Thêm nhân vật / đồ vật

Lấy nhân vật gần giống nhất làm mẫu (`data/characters/may-in-01.json` cho đồ vật, `sep-hung.json` cho người).

## Dữ liệu

- [ ] id không dấu, chưa tồn tại (`ls data/characters/`), không đổi về sau.
- [ ] `data/characters/<id>.json`: `schemaVersion`, `id`, `name`, `kind` (`person` | `object` | `animal`), `role`, `personality[]`, `catchphrase`, `secret` (điều nó biết mà người khác không biết – lõi của POV), `prompt` (câu phong cách chung ở `data/world.json` › `style`), `colors[]`, `media.sheet`, `media.model` (khoá `media://`), `voice`, `homeLocations[]`.
- [ ] Đồ vật: `anthropomorphism` (mắt, miệng, tay chân ở đâu) – theo quy tắc chung của thế giới, không tự chế kiểu mới.
- [ ] Trường mới chưa có trong `schemas/schema.json` → thêm vào schema trước.
- [ ] `node scripts/validate.mjs` sạch.

## Tạo hình

- [ ] Theo `docs/05-tao-hinh-dau-tien.md`: concept → character sheet (bản chốt) → lưu `media/images/characters/<id>_concept_v1.png`, `<id>_sheet_v1.png`.
- [ ] 3D theo `docs/07-tao-hinh-chat-luong-cao.md` và *Quy tắc asset 3D* trong `CLAUDE.md`: đơn vị mét, Y lên, nhìn +Z, gốc ở chân, xương đúng tên, shape keys đúng tên, empty `pov_eye`.
- [ ] Hai bản: `<id>_v1_hi.glb` (render) và `<id>_v1.glb` (web, ≤ 20k tam giác, texture 1K).
- [ ] Asset tải từ ngoài dùng cho nhân vật → `add-asset`, thêm id vào `usedAssets[]`.

## Giọng

- [ ] Chọn giọng (vùng miền, tốc độ) khác hẳn nhân vật đã có; ghi `voice.voiceId`. Đọc thử catchphrase.

## Dùng trong tình huống / web

- [ ] Thêm vào `characters[]` của tình huống liên quan (`add-scenario` nếu tạo tình huống mới) + kịch bản POV `stories/<tinh-huong>/pov-<id>.md`.
- [ ] GĐ 4+: hiện trong outliner, có POV (dùng `pov_eye` + `fov`), màu nhóm đúng (Người / Đồ vật).
- [ ] Prototype (`docs/prototype/the-gioi-3d.html`) chỉ cập nhật khi người dùng muốn xem thử.

## Xong

`node scripts/validate.mjs`, `node scripts/check-docs.mjs`, ghi việc thử tay (xem model, nghe giọng) vào `docs/tasks/checks.md`, rồi `wrap-up` (commit `data: thêm nhân vật <tên>`).
