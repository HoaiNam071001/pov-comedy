# Lộ trình

7 giai đoạn (0–6), khớp với sơ đồ trong [kien-truc.html](kien-truc.html). Thời gian tính cho một người làm bán thời gian; giai đoạn 1 và 2 có thể làm song song.

| GĐ | Tên | Thời gian | Trạng thái |
|---|---|---|---|
| 0 | Nền tảng | Tuần 1 | ✅ Xong |
| 1 | Nhân vật | Tuần 1–3 | ▶ Đang làm |
| 2 | Thế giới khu phố | Tuần 3–6 | Chờ |
| 3 | Video MVP | Tuần 5–8 | Chờ |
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
- [ ] Cài Blender, học cơ bản (tutorial "donut" của Blender Guru): điều hướng, sửa vật thể, camera, render
- [ ] Đưa Máy in qua Meshy hoặc Tripo → mở `.glb` trong Blender

Làm Máy in trước vì đồ vật hình khối đơn giản ra 3D đẹp nhất; đi hết quy trình một lần rồi mới làm nhân vật người.

---

## GĐ 0 – Nền tảng ✅

Mục tiêu: có repo, mô hình dữ liệu và quy ước để mọi bước sau ghi vào cùng một chỗ.

- [x] Repo `pov-comedy`, tài liệu `docs/01–04`
- [x] Mô hình dữ liệu `data/`, `schemas/schema.json`, khoá `media://`, `config/storage.json`
- [x] `scripts/validate.mjs`
- [x] Dữ liệu mẫu: tình huống "Sáng thứ Hai", 3 nhân vật, 2 video POV
- [x] Trang kiến trúc `docs/kien-truc.html`

**Xong khi:** validate chạy sạch, cấu trúc `media/` thống nhất.

## GĐ 1 – Nhân vật ▶

Mục tiêu: chốt phong cách, dựng 4–5 nhân vật/đồ vật 3D có xương và giọng.

- [x] Chốt 4 quyết định: engine Blender, render thuần 3D cho MVP, giọng người thật + AI, phong cách hoạt hình chi tiết theo Máy in già (xem `decisions.md`)
- [ ] Chốt danh sách nhân vật: Máy in già, Sếp Hùng, Minh, Ghế xoay (đã có hồ sơ + sheet) + 0–1 nữa nếu cần
- [ ] Sinh character sheet (ảnh) bằng Codex theo `prompt` trong `data/characters/*.json` – cách gọi ở `docs/07-tao-hinh-chat-luong-cao.md`; xong cả 4 (`may-in-01`, `sep-hung`, `minh-nhan-vien`, `ghe-xoay`), chờ người dùng duyệt ảnh; model Codex: `gpt-6-luna`
- [ ] Mỗi nhân vật đi đủ 6 bước: hồ sơ → concept → sheet → ảnh→3D → chỉnh & rig → giọng & duyệt
- [ ] Cập nhật `data/characters/*.json` (prompt, media, voiceId)
- [x] Thêm `.github/workflows/ci.yml` chạy validate + check-docs trên mỗi push / PR
- [x] Quy tắc dự án: `CLAUDE.md`, skill `.claude/skills/`, hook trạng thái, `check-docs.mjs`, cấu trúc thư mục (`docs/08`)
- [x] Tạo `tools/blender/check_asset.py`: kiểm quy ước asset (đơn vị, Apply transforms, gốc ở chân, tên bone, shape keys, `pov_eye`) – chạy `blender -b <file>.blend --python tools/blender/check_asset.py -- <person|object>`; `prepare_object.py` chuẩn hoá model thô của đồ vật + gắn rig khởi điểm (xem `docs/05`)

Công cụ: AI ảnh (Codex), Meshy / Tripo / Hunyuan3D, Blender, Mixamo, ElevenLabs.

**Xong khi:** mỗi nhân vật xoay 4 góc vẫn nhận ra, cùng phong cách, có giọng đọc thử 3 câu.

## GĐ 2 – Thế giới khu phố

Mục tiêu: khu phố 3–4 địa điểm, ánh sáng đổi theo giờ, camera đặt sẵn.

- [ ] Chọn bộ asset (Kenney, Quaternius, Megascans, Poly Haven), ghi vào `data/assets/`
- [ ] Dựng văn phòng tầng 3 trước, sau đó ngã tư, quán cà phê, chung cư
- [ ] Ánh sáng 5 khung giờ (sáng, trưa, chiều, tối, đêm)
- [ ] Xuất bản nhẹ cho web bằng gltf-transform (Draco/Meshopt, KTX2)
- [ ] `data/locations/*.json` cho từng địa điểm

**Xong khi:** render 1 địa điểm ở 5 khung giờ; `world-web_v1.glb` dưới ~10 MB.

## GĐ 3 – Video MVP

Mục tiêu: 1 tình huống ra 3–5 video POV, đăng thử để đo phản ứng.

- [ ] Viết kịch bản POV cho "Sáng thứ Hai" vào `stories/sang-thu-hai/`
- [ ] Đi đủ 8 bước sản xuất (xem [03-quy-trinh-san-xuat.md](03-quy-trinh-san-xuat.md)), qua 3 cổng duyệt: storyboard, animatic, QC
- [ ] Đăng TikTok / YouTube Shorts / Reels, điền `youtubeId`, `status = published`
- [ ] Ghi chi phí mỗi tập

**Xong khi:** đăng trên 2 nền tảng, có số liệu tỉ lệ xem hết và tỉ lệ xem tiếp POV khác.

## GĐ 4 – Web xem thế giới

Mục tiêu: người xem chọn địa điểm, giờ, POV trên bản đồ 3D.

- [ ] Chuyển repo sang pnpm workspaces theo `docs/08-cau-truc-thu-muc.md`: `apps/web`, `packages/schema`, `packages/core`, `packages/world3d`, `packages/ui`, `packages/i18n`, `packages/config`
- [ ] Chuyển `scripts/lib/media.mjs` vào `packages/schema` (`resolveMedia`), `validate.mjs` dùng lại schema zod
- [ ] Next.js (static export) + React Three Fiber + drei + zustand + Tailwind
- [ ] Đẩy `media/` lên Cloudflare R2, đổi `config/storage.json` → `"r2"`
- [ ] Deploy Cloudflare Pages (preview cho mỗi PR)

**Xong khi:** tải dưới 3 giây trên 4G; đổi POV giữ đúng mốc thời gian.

## GĐ 5 – Studio nội bộ

Mục tiêu: gom việc tạo asset vào một web nội bộ, theo dõi chi phí.

- [ ] `apps/studio` (Next.js App Router) + Supabase (Postgres, Auth)
- [ ] Job nền (Trigger.dev hoặc Inngest) gọi Meshy, ElevenLabs, fal.ai
- [ ] Script import `data/` → Supabase

**Xong khi:** làm một tập mới không cần mở 5 công cụ rời.

## GĐ 6 – App và cộng đồng

Mục tiêu: app di động, tài khoản, bình luận, bối cảnh mới.

- [ ] `apps/mobile` (Expo, expo-video)
- [ ] Đăng nhập, bình luận, yêu thích (Supabase)
- [ ] Bối cảnh mới: trường học, gia đình, quán cà phê

**Xong khi:** người xem quay lại hằng tuần, có nguồn thu đầu tiên.
