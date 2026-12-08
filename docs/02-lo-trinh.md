# Lộ trình

7 giai đoạn (0–6), khớp với sơ đồ trong [kien-truc.html](kien-truc.html). Thời gian tính cho một người làm bán thời gian; giai đoạn 1 và 2 có thể làm song song.

| GĐ | Tên | Thời gian | Trạng thái |
|---|---|---|---|
| 0 | Nền tảng | Tuần 1 | ✅ Xong |
| 1 | Nhân vật (2D) | Tuần 1–3 | ✅ Xong |
| 2 | Bối cảnh 2D | Tuần 3–6 | ✅ Xong |
| 3 | Video MVP | Tuần 5–8 | ▶ Đang làm |
| 4 | Web xem thế giới | Tháng 3 | Chờ |
| 5 | Studio nội bộ | Tháng 4+ | Chờ |
| 6 | App và cộng đồng | Khi có khán giả | Chờ |

---

## ▶ Bắt đầu ngay

**Hôm nay**
- [ ] Clone repo: `git clone https://github.com/HoaiNam071001/pov-comedy`
- [ ] Cài Node.js, chạy `node scripts/validate.mjs` → thấy "✓ Dữ liệu hợp lệ"
- [ ] Đặt thư mục dự án (hoặc `media/`) trong Google Drive để tự backup
- [ ] Tạo 4–8 concept **Máy in già**, chọn 1 bản (prompt: [05-tao-hinh-dau-tien.md](05-tao-hinh-dau-tien.md))

**Tuần này**
- [ ] Character sheet Máy in → bản này là **phong cách chuẩn** của cả dự án
- [x] ~~Blender / Meshy~~ – bỏ cùng hướng 3D (2026-12-08)

Làm Máy in trước để chốt phong cách; đi hết quy trình một lần rồi mới làm các nhân vật khác.

---

## GĐ 0 – Nền tảng ✅

Mục tiêu: có repo, mô hình dữ liệu và quy ước để mọi bước sau ghi vào cùng một chỗ.

- [x] Repo `pov-comedy`, tài liệu `docs/01–04`
- [x] Mô hình dữ liệu `data/`, `schemas/schema.json`, khoá `media://`, `config/storage.json`
- [x] `scripts/validate.mjs`
- [x] Dữ liệu mẫu: tình huống "Sáng thứ Hai", 3 nhân vật, 2 video POV
- [x] Trang kiến trúc `docs/kien-truc.html`

**Xong khi:** validate chạy sạch, cấu trúc `media/` thống nhất.

## GĐ 1 – Nhân vật (2D) ▶

*(Đổi hướng 2026-12-08: bỏ 3D, xem `decisions.md`.)*

Mục tiêu: 4 nhân vật dùng được cho video 2D từ character sheet đã duyệt, có giọng.

- [x] Chốt phong cách hoạt hình chi tiết theo Máy in già; danh sách nhân vật: Máy in già, Sếp Hùng, Minh, Ghế xoay
- [x] Sinh + duyệt 4 character sheet bằng Codex (`may-in-01`, `sep-hung`, `minh-nhan-vien`, `ghe-xoay`)
- [x] Tách 8 ô của mỗi sheet khỏi nền (4 góc nhìn + 4 biểu cảm → `media/images/characters/<id>/<id>_<ô>.png`, PNG trong suốt) bằng `tools/images/cut_sheet.py` (rembg chạy cục bộ), cả 4 nhân vật đạt
- [x] Bộ biểu cảm còn thiếu so với kịch bản (sinh thêm bằng Codex Luna khi cần), chốt tên biểu cảm theo từng nhân vật (mỗi nhân vật +2, tổng 6 biểu cảm; Ghế xoay cần người dùng nhìn lại) *(người dùng yêu cầu 2026-12-08)*
- [x] Đổi dữ liệu sang media 2D: `schemaVersion` 2, `media.views` + `media.expressions`, location bỏ `model` (thêm `backgrounds`), world bỏ `map`, xoá asset 3D Kenney; script `scripts/migrate/002-sang-2d.mjs`; `validate.mjs` kiểm schemaVersion + trường lồng
- [x] Giọng: thử 3 câu mỗi nhân vật – đã sinh 12 file bằng Edge TTS (`tools/audio/voice_test.py`, không cần key); người dùng đã nghe (2026-12-08). Giọng cuối chọn sau (người thật cho vai chính, theo `decisions.md`)
- [x] CI, quy tắc dự án, skill, `check-docs.mjs`
- [x] 3D (Blender, rig, `check_asset.py`): **bỏ hẳn**, đã xoá `tools/blender/` và `media/models/`
- [x] Viết lại `docs/kien-truc.html` cho hướng 2D (đã xong 2026-12-08, bỏ banner cảnh báo); xem lại `docs/prototype/the-gioi-3d.html` (chỉ giữ làm tham chiếu token UI) và `docs/01` mục 2–3

**Xong khi:** mỗi nhân vật có bộ ảnh biểu cảm nhận ra được, cùng phong cách, có giọng đọc thử 3 câu.

## GĐ 2 – Bối cảnh 2D

Mục tiêu: 3–4 phông nền (văn phòng, ngã tư, quán cà phê, chung cư) cùng phong cách nhân vật, theo giờ trong ngày.

- [x] Sinh phông nền bằng Codex: 4 địa điểm (văn phòng, ngã tư, quán cà phê, chung cư) × 5 khung giờ, mỗi nơi một góc
- [x] `data/locations/*.json` trỏ tới ảnh nền qua `media://` (trường `backgrounds`)
- [x] Chốt cách thể hiện "POV" bằng 2D: cảnh chung + góc nhìn theo nhân vật – ghi `decisions.md`

**Xong khi:** văn phòng có đủ 5 khung giờ, nhân vật đặt vào nền vẫn hợp phong cách.

## GĐ 3 – Video MVP

Mục tiêu: 1 tình huống ra 3–5 video POV (motion-comic 2D), đăng thử để đo phản ứng. *Quy trình 8 bước ở `03-quy-trinh-san-xuat.md` còn viết cho 3D – sửa lại khi vào GĐ này.*

- [x] Viết kịch bản POV cho "Sáng thứ Hai" vào `stories/sang-thu-hai/` (3 POV: máy in, sếp Hùng, Minh)
- [ ] Đi đủ 8 bước sản xuất (xem [03-quy-trinh-san-xuat.md](03-quy-trinh-san-xuat.md)), qua 3 cổng duyệt: storyboard, animatic, QC
  - [x] Sửa quy trình cho 2D / CapCut, chốt công cụ dựng
  - [x] Storyboard 3 POV – đã duyệt (cổng 1)
  - [x] Danh sách lồng tiếng `stories/sang-thu-hai/long-tieng.md` (22 dòng + 1 dòng sếp)
  - [x] Dựng animatic 3 POV bằng `tools/video/animatic.py` (shot ở `stories/sang-thu-hai/animatic/*.json`, ra `media/videos/animatic/`) – **chờ duyệt (cổng 2)**
  - [ ] Người dùng tự thu 23 file thoại theo `long-tieng.md`
  - [ ] Dựng bản tinh ở CapCut (ghép giọng, SFX, nhạc), QC
- [ ] Đăng TikTok / YouTube Shorts / Reels, điền `youtubeId`, `status = published`
- [ ] Ghi chi phí mỗi tập

**Xong khi:** đăng trên 2 nền tảng, có số liệu tỉ lệ xem hết và tỉ lệ xem tiếp POV khác.

## GĐ 4 – Web xem thế giới

Mục tiêu: người xem chọn địa điểm, giờ, POV. *Bỏ 3D: không dùng R3F / `packages/world3d`; thay bằng `packages/scene` (cảnh 2D), chốt lại khi vào giai đoạn này.*

- [ ] Chuyển repo sang pnpm workspaces theo `docs/08-cau-truc-thu-muc.md`: `apps/web`, `packages/schema`, `packages/core`, `packages/scene`, `packages/ui`, `packages/i18n`, `packages/config`
- [ ] Chuyển `scripts/lib/media.mjs` vào `packages/schema` (`resolveMedia`), `validate.mjs` dùng lại schema zod
- [ ] Next.js (static export) + zustand + Tailwind; cảnh 2D (Canvas / DOM) chốt khi vào GĐ 4
- [ ] Đẩy `media/` lên Cloudflare R2, đổi `config/storage.json` → `"r2"`
- [ ] Deploy Cloudflare Pages (preview cho mỗi PR)

**Xong khi:** tải dưới 3 giây trên 4G; đổi POV giữ đúng mốc thời gian.

## GĐ 5 – Studio nội bộ

Mục tiêu: gom việc tạo asset vào một web nội bộ, theo dõi chi phí.

- [ ] `apps/studio` (Next.js App Router) + Supabase (Postgres, Auth)
- [ ] Job nền (Trigger.dev hoặc Inngest) gọi ElevenLabs, Codex / fal.ai
- [ ] Script import `data/` → Supabase

**Xong khi:** làm một tập mới không cần mở 5 công cụ rời.

## GĐ 6 – App và cộng đồng

Mục tiêu: app di động, tài khoản, bình luận, bối cảnh mới.

- [ ] `apps/mobile` (Expo, expo-video)
- [ ] Đăng nhập, bình luận, yêu thích (Supabase)
- [ ] Bối cảnh mới: trường học, gia đình, quán cà phê

**Xong khi:** người xem quay lại hằng tuần, có nguồn thu đầu tiên.
