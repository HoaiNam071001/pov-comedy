# Nhật ký

Chỉ thêm dòng bằng `>>`, không sửa dòng cũ. Mẫu: `- **YYYY-MM-DD** – <việc>. <kiểm tra: lệnh nào OK / chưa thử tay>.`

- **2026-12-08** – Khởi tạo repo, phân tích công nghệ, lộ trình, quy trình sản xuất, mẫu character bible.
- **2026-12-08** – Mô hình dữ liệu local-first (`data/`, `media://`, `config/storage.json`), dữ liệu mẫu, `validate.mjs`. validate OK.
- **2026-12-08** – Trang kiến trúc dạng sơ đồ tương tác, lộ trình 7 giai đoạn, hướng dẫn tạo hình đầu tiên.
- **2026-12-08** – Prototype viewer 3D (POV trực tiếp, lưới 4 POV, timeline) theo phong cách Ghosthand; bản đồ tính năng. Chạy thử headless OK, chưa thử tay.
- **2026-12-08** – Hướng dẫn tạo hình chất lượng cao.
- **2026-12-08** – Quy tắc dự án: CLAUDE.md, skill, hook trạng thái, check-docs, CI. validate + check-docs OK.
- **2026-12-08** – Chốt 4 quyết định GĐ 1 (Blender, render thuần 3D, giọng người thật + AI, phong cách hoạt hình chi tiết theo Máy in già); ghi `decisions.md`, tick lộ trình. Kiểm tra: validate + check-docs OK.
- **2026-12-08** – Thêm `AGENTS.md` cho Codex / agent khác (trỏ về CLAUDE.md, ranh giới nhánh), thêm vào README. Kiểm tra: validate + check-docs OK.
- **2026-12-08** – Dùng Codex (extension VS Code) sinh `may-in-01_sheet_v1.png` (chờ người dùng duyệt); ghi cách gọi vào docs/07, thêm việc vào GĐ 1.
- **2026-12-08** – Thêm nhân vật Ghế xoay (`data/characters/ghe-xoay.json`, sheet sinh bằng Codex gpt-6-luna sau khi so với sol); thêm `tools/blender/check_asset.py` (Blender 5.3 đã cài sẵn). Kiểm tra: validate + check-docs OK.
- **2026-12-08** – Thêm `tools/blender/prepare_object.py` (model thô → .blend đúng quy ước + rig root/lid/eye_L/eye_R + pov_eye), hướng dẫn từng bước ở docs/05. Thử trên khối mẫu: check_asset đạt. Chưa thử trên model thật (chờ ảnh→3D).
- **2026-12-08** – Người dùng duyệt 4 sheet (Máy in già, Sếp Hùng, Minh, Ghế xoay); chốt danh sách nhân vật GĐ 1. Bước tiếp: ảnh→3D cho Máy in già.
- **2026-12-08** – Thêm `tools/media-browser/` (xem media, mở Blender, tab Kế hoạch) và `tools/blender/build_may_in.py` (Luna dựng Máy in già thô từ khối, check_asset đạt). Mới thử bằng curl (list, chặn ../, chặn không token / host lạ), chưa mở trên trình duyệt.
- **2026-12-08** – media-browser: tab Media đổi sang danh sách phẳng toàn bộ file (badge loại, cột thư mục, lọc theo loại, tìm kiếm, sắp xếp); không đi theo symlink. Thử bằng curl, chưa mở trên trình duyệt.
- **2026-12-08** – Luna dựng model thô cho Ghế xoay, Sếp Hùng, Minh (`tools/blender/build_<id>.py`), cả 3 đạt check_asset. Minh còn lỗi: giày tách rời chân, cổ áo trông như râu. Chưa thử rig chuyển động thật.
- **2026-12-08** – Kế hoạch (người dùng yêu cầu): bỏ hướng 3D, làm 2D (motion-comic) từ character sheet đã duyệt. Cập nhật decisions.md + GĐ 1–4 trong lộ trình. Chưa sửa schema, CLAUDE.md (quy tắc asset 3D / R3F), docs 03/05/07 – làm ở các mục GĐ 1–3.
- **2026-12-08** – Thêm `tools/images/cut_sheet.py` (rembg isnet-general-use, venv ngoài repo): tách 8 ô × 4 sheet ra `media/images/characters/<id>/`, xem lại bằng mắt trên nền hồng, sạch cả 4. Biểu cảm đặt tạm expr_1..4 (chưa gán tên).
- **2026-12-08** – Xoá `tools/blender/` (8 script) và `media/models/` (.blend thử) theo yêu cầu: hướng 2D không cần. Còn dấu vết 3D ở docs/05, 07, CLAUDE.md, schema, media-browser (nút mở Blender) – dọn ở các mục GĐ 1.
- **2026-12-08** – Đổi schema sang 2D (schemaVersion 2): nhân vật có media.views + media.expressions (đặt tên biểu cảm, đổi tên 32 file local thêm _v1), location bỏ model/thêm backgrounds, world bỏ map, xoá asset Kenney. Script scripts/migrate/002-sang-2d.mjs; validate kiểm schemaVersion + trường lồng. Cập nhật CLAUDE.md (quy tắc asset 2D), docs/04, media/README. Còn: docs/05, 07, 03, prototype, media-browser, ghi chú R3F trong CLAUDE.md.
- **2026-12-08** – Dọn dấu vết 3D: viết lại docs 03/05/07, sửa 01 (banner), 04, 06, 08, README, AGENTS, CLAUDE.md (bỏ quy tắc R3F, world3d→scene), 5 skill, check-docs (luật import scene), media-browser (bỏ mở Blender), checks.md (bỏ mục prototype 3D). Còn: kien-truc.html (banner), prototype/the-gioi-3d.html (giữ làm tham chiếu UI).
- **2026-12-08** – Nạp tiêu chuẩn kỹ thuật: thêm docs/09-tieu-chuan-ky-thuat.md (trỏ tới engineering-standards, nêu chỗ khác chuẩn), cập nhật CLAUDE.md + README. check-docs: xem lần chạy sau.
- **2026-12-08** – GĐ 1: thêm 8 biểu cảm (smug/pained, impressed/flustered, relieved/proud, smug/weary), tách nền rembg; bản Codex chép của ghe-xoay hỏng CRC chunk caBX nên cắt từ ~/.codex/generated_images. Kiểm tra: validate + check-docs OK; chưa thử tay ảnh Ghế xoay.
- **2026-12-08** – GĐ 1: viết lại docs/kien-truc.html sang 2D (công cụ, pipeline, repo packages/scene, dữ liệu, Gantt, quyết định). Kiểm tra: cú pháp JS + check-docs OK; chưa mở trình duyệt.
- 2026-12-08: giọng thử GĐ 1 – sinh 12 file Edge TTS (tools/audio/voice_test.py); service từ chối rate ≥ +10% và hay ngắt kết nối nên script có thử lại; chờ nghe duyệt
- 2026-12-08: người dùng đã nghe 12 file giọng thử, chốt commit
- 2026-12-08: người dùng thử tay xong 2 mục (ảnh Ghế xoay smug/weary, kien-truc.html) – ok; GĐ 1 hoàn tất
2026-12-08 | chốt GĐ 2: 4 địa điểm × 5 phông, chốt POV 2D; sang GĐ 3
- 2026-12-08: GĐ 3 – viết 3 kịch bản POV sang-thu-hai + bản ghi video POV Minh
- 2026-12-08: GĐ 3 – chốt CapCut, sửa quy trình 2D, viết storyboard 3 POV
- 2026-12-08: GĐ 3 – duyệt storyboard (cổng 1), viết danh sách lồng tiếng
- 2026-12-08: GĐ 3 – thêm tools/video/animatic.py, dựng animatic 3 POV Sáng thứ Hai
