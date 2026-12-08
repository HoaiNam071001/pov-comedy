---
name: add-asset
description: Dùng một asset tải từ ngoài (model 3D, texture, HDRI, âm thanh, nhạc, font) – vd "lấy bộ nhà của Kenney", "dùng tiếng còi xe từ Freesound". Kiểm giấy phép, đặt file đúng chỗ, ghi bản ghi asset.
---

# Thêm asset ngoài

Không có bản ghi asset = không được dùng trong video / web.

## 1. Kiểm giấy phép (trước khi tải)

- [ ] Ghi đúng giấy phép từ trang gốc (CC0, CC-BY, Fab Standard License, Royalty-free…), không đoán.
- [ ] `commercialUse`: được dùng thương mại không (kênh có quảng cáo = thương mại).
- [ ] `attributionRequired`: CC-BY phải ghi công → thêm vào phần ghi công của video / web.
- [ ] Không rõ giấy phép, cấm thương mại, hoặc "editorial only" → **không dùng**, báo người dùng.
- [ ] Nhạc / giọng AI: chỉ dùng gói có quyền thương mại.

## 2. Đặt file

- [ ] File vào `media/` đúng nhóm: `models/vendor/<id>/`, `images/textures/`, `audio/sfx/`, `audio/music/`… (không commit `media/`).
- [ ] Model: kiểm đơn vị, trục, tỉ lệ theo *Quy tắc asset 3D* trong `CLAUDE.md` trước khi đưa vào cảnh.

## 3. Ghi bản ghi

- [ ] `data/assets/<id>.json`: `schemaVersion`, `id`, `name`, `type`, `source` (URL gốc), `license`, `commercialUse`, `attributionRequired`, `files[]` (khoá `media://`), `notes`.
- [ ] Thêm id vào `usedAssets[]` của địa điểm / nhân vật dùng nó.
- [ ] `node scripts/validate.mjs` sạch.

## Xong

`wrap-up` (commit `asset: thêm <tên> (<giấy phép>)`).
