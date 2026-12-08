# Thế giới, dữ liệu và lưu trữ

## 1. Nguyên tắc

**Lưu local trước, lên web sau — nhưng thiết kế dữ liệu ngay từ đầu để chuyển đổi không phải sửa gì ngoài cấu hình.**

Tách làm hai phần độc lập:

| Phần | Là gì | Lưu ở đâu bây giờ | Lưu ở đâu khi lên web |
|---|---|---|---|
| **Metadata** | Mô tả thế giới: địa điểm, nhân vật, tình huống, video, asset | `data/*.json` trong repo (Git) | Vẫn là JSON (web tĩnh đọc trực tiếp) → sau này có thể import vào Postgres/Supabase |
| **Media** | File nặng: ảnh nhân vật / phông nền, video, âm thanh | `media/` trên máy (không commit) + backup ổ ngoài/Drive | Cloudflare R2 (ảnh) + YouTube/Stream (video) |

Metadata **không bao giờ chứa đường dẫn tuyệt đối**. Mọi file media được tham chiếu bằng **khoá logic**:

```
media://images/characters/may-in-01/may-in-01_front_v1.png
```

Khoá này được dịch ra đường dẫn thật bởi `config/storage.json`:

| Backend | `media://images/characters/may-in-01/may-in-01_front_v1.png` thành |
|---|---|
| `local` | `./media/images/characters/may-in-01/may-in-01_front_v1.png` |
| `r2` | `https://<cdn-cua-ban>/images/characters/may-in-01/may-in-01_front_v1.png` |

→ Chuyển lên web = upload thư mục `media/` lên R2 với cùng cấu trúc + đổi `"active": "r2"`. Không phải sửa file JSON nào.

## 2. Thế giới trên web (giai đoạn sau)

- **Bỏ 3D (2026-12-08)**: nhân vật là ảnh 2D tách từ character sheet, phông nền là ảnh theo khung giờ; web 2D tương tác (cách thể hiện POV chốt ở GĐ 2 / 4).
- **Trải nghiệm**: chọn địa điểm → kéo thanh thời gian → bấm nhân vật/đồ vật → phát video POV của nó ở tình huống đó.
- Web tĩnh (Cloudflare Pages / GitHub Pages) đọc `data/*.json` → miễn phí, gần như không thể sập.

## 3. Mô hình dữ liệu

Mỗi thực thể là **một file JSON**, tên file = `id` (dễ xem diff trên Git, ít xung đột).

```
data/
  world.json              Thông tin chung + các khung giờ
  locations/<id>.json     Địa điểm
  characters/<id>.json    Nhân vật & đồ vật
  scenarios/<id>.json     Tình huống + timeline gốc
  videos/<id>.json        Video POV
  assets/<id>.json        Asset bên ngoài + giấy phép
schemas/schema.json       Định nghĩa trường bắt buộc, giá trị hợp lệ, tham chiếu
config/storage.json       Cấu hình backend media
media/                    File nặng (KHÔNG commit)
```

### Quan hệ

```
world ─┬─ locations ──< scenarios >── characters
       │                   │
       │                   └──< videos (mỗi video = 1 POV của 1 character)
       │                            └── cameos: character xuất hiện ở giây thứ mấy
       └─ assets (được characters/locations tham chiếu qua usedAssets)
```

### Quy tắc

1. **id**: chữ thường không dấu, gạch ngang (`nga-tu-ben-thanh`). Đã tạo thì **không đổi**.
2. Tham chiếu giữa các file chỉ bằng `id`.
3. Media chỉ bằng khoá `media://...`; file có hậu tố phiên bản `_v1`, `_v2`.
4. Thời gian trong ngày dạng `HH:MM`; mốc trong video tính bằng giây.
5. Mọi asset tải từ ngoài phải có bản ghi trong `data/assets/` kèm **nguồn và giấy phép**.
6. Mỗi file có `schemaVersion` để sau này nâng cấp cấu trúc có thể viết script chuyển đổi.

## 4. Kiểm tra dữ liệu

```
node scripts/validate.mjs
```

Script (không cần cài thư viện) kiểm tra:
- JSON hợp lệ, `id` trùng tên file, không trùng lặp
- Trường bắt buộc theo từng loại
- Mọi tham chiếu `id` đều tồn tại
- Mọi khoá `media://` có file thật trong `media/` (khi backend là `local`) — thiếu thì cảnh báo

Chạy trước mỗi lần commit.

## 5. Lộ trình chuyển đổi

| Bước | Việc | Sửa gì |
|---|---|---|
| Bây giờ | Làm việc hoàn toàn local | — |
| Lên web xem thử | Đẩy `media/` lên R2 (rclone hoặc wrangler), web tĩnh đọc `data/` | `config/storage.json` → `"active": "r2"` |
| Video công khai | Đăng YouTube, điền `youtubeId` vào file video | Thêm trường, không xoá `file` |
| Cần tài khoản/bình luận | Import `data/*` vào Supabase (mỗi thư mục = 1 bảng), JSON vẫn là nguồn gốc nội dung | Viết script import |

## 6. Backup

- `data/`: Git + GitHub (đã có lịch sử).
- `media/`: ổ ngoài + Google Drive (hoặc R2 khi lên web). Giữ ít nhất 2 bản.
- File dự án gốc (`.blend`, project Unreal): để trong `media/source/` hoặc thư mục riêng, cũng backup 2 nơi.

## 7. Công cụ & kho asset

**3D**: Blender, Unreal Engine 5, Meshy / Tripo / Hunyuan3D (đồ vật từ ảnh), Mixamo, Cascadeur.

**Kho asset 3D**:
- Quixel Megascans trên Fab — miễn phí toàn bộ từ 11/2026, giấy phép Fab Standard dùng được trong mọi engine/công cụ.
- Poly Haven, ambientCG — HDRI, texture, model CC0.
- Kenney, Quaternius — low-poly CC0, hợp cho bản web nhẹ.
- Sketchfab, BlenderKit — kiểm tra giấy phép từng model.

**Âm thanh**: ElevenLabs (giọng + SFX), Adobe Podcast Enhance (làm sạch giọng thu), Audacity / DaVinci Fairlight (mix), nhạc AI chỉ dùng gói có quyền thương mại.

**Kho âm thanh**: Freesound (xem giấy phép từng file), Pixabay, YouTube Audio Library, Mixkit, Sonniss GDC bundle. **Tự thu âm thanh Việt Nam** (xe máy, rao hàng, quán xá) bằng điện thoại — thứ kho quốc tế không có.

## 8. Lưu ý gói miễn phí khi lên web (kiểm tra lại trước khi dùng)

- Cloudflare R2: 10 GB lưu trữ/tháng miễn phí, không tính phí băng thông tải xuống.
- Supabase free: 500 MB database, 1 GB file, 2 dự án; tự tạm dừng nếu 7 ngày không có truy vấn → chỉ dùng cho phần tương tác, nội dung chính giữ ở JSON.
- Video: YouTube nhúng là cách miễn phí nhất.

## Nhân vật (schemaVersion 2)

`media.sheet` (sheet gốc), `media.views` (`front`, `three_quarter`, `side`, `back`), `media.expressions` (tên biểu cảm → ảnh, tên tự do theo nhân vật). Location: `backgrounds` (timeSlot → ảnh nền, điền ở GĐ 2). Nâng từ v1: `scripts/migrate/002-sang-2d.mjs`.
