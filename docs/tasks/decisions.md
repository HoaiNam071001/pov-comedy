# Quyết định đã chốt

Không bàn lại điều đã chốt. Muốn đổi → skill `new-request`: ghi *thay bởi*, ngày, lý do; không xoá dòng cũ.

| Ngày | Quyết định | Lý do |
|---|---|---|
| 2026-12-08 | Ý tưởng: một tình huống – nhiều POV, nhân vật 3D cố định (*phần "3D" thay bởi 2026-12-08 dưới*) | Ý tưởng gốc của dự án |
| 2026-12-08 | Lưu local trước, lên web sau; dữ liệu JSON tách khỏi file nặng (`media://` + `config/storage.json`) | Miễn phí, chuyển đổi chỉ sửa cấu hình |
| 2026-12-08 | JSON trong `data/` là nguồn sự thật cho video, web, app, studio | Một nguồn, kiểm được bằng `validate.mjs` |
| 2026-12-08 | Lộ trình 7 giai đoạn (0–6), xem `docs/02-lo-trinh.md` | Mỗi giai đoạn ra một thứ dùng được |
| 2026-12-08 | Web dựng POV trực tiếp bằng 3D (three.js / R3F); video render sẵn cho mạng xã hội *(thay bởi 2026-12-08: bỏ 3D)* | POV cho mọi đồ vật, lưới nhiều POV, chia sẻ đúng mốc |
| 2026-12-08 | Giao diện theo phong cách Ghosthand (Slate, một màu nhấn, mono cho số) | Người dùng chọn: chuyên nghiệp, kỹ thuật |
| 2026-12-08 | Nhân vật chất lượng cao dựng bằng công cụ 3D (Blender…), AI image-to-3D chỉ làm bản thô *(thay bởi 2026-12-08: bỏ 3D)* | Cần cận cảnh đẹp cho video 3D |
| 2026-12-08 | Engine 3D chính: **Blender** làm lõi, Unreal sau nếu cần *(thay bởi 2026-12-08: bỏ 3D)* | Miễn phí, đủ cho dựng hình, rig, render; nhiều tài liệu |
| 2026-12-08 | Render MVP: **thuần 3D** (Blender), thử AI video-to-video sau *(thay bởi 2026-12-08: bỏ 3D)* | Ổn định, nhân vật nhất quán giữa các POV |
| 2026-12-08 | Giọng: **người thật cho nhân vật chính + AI cho phụ** | Vai chính cần cảm xúc, vai phụ cần nhanh và rẻ |
| 2026-12-08 | Phong cách: **hoạt hình chi tiết**, chốt bằng nhân vật mẫu Máy in già *(thay bởi 2026-12-08: bỏ 3D)* | Một nhân vật mẫu làm chuẩn cho cả dự án |
| 2026-12-08 | **Bỏ hướng 3D**: làm bằng ảnh 2D từ character sheet đã duyệt (motion-comic: cắt sprite, pan / zoom, đổi biểu cảm, lồng tiếng). Giữ nguyên phong cách hoạt hình chi tiết của sheet | Model 3D dựng ra không đạt chất lượng; cần kiểm chứng ý tưởng "một tình huống – nhiều POV" nhanh, rẻ trước |
| 2026-12-08 | ~~Giữ code Blender làm tham khảo~~ → **xoá** `tools/blender/` và `media/models/` (file .blend thử) | Người dùng: theo plan không cần nữa; code cũ vẫn xem được trong lịch sử git (trừ 2 script chưa commit) |
| 2026-12-08 | **POV bằng 2D = cảnh chung + góc nhìn theo nhân vật**: mỗi POV dùng cùng ảnh phông của địa điểm + khung giờ (`backgrounds`), cắt / pan / zoom theo vị trí nhân vật đó; nhân vật khác là sprite; POV chính có khung viền, thoại nội tâm, biểu cảm riêng. Không sinh phông riêng cho từng POV | Dùng đúng phông đã có, bố cục nhất quán giữa các POV, rẻ; lưới nhiều POV chỉ là nhiều khung cùng một phông |
| 2026-12-08 | **Dựng video 2D bằng CapCut (tạm)**; storyboard viết thành bảng shot để dựng theo. Đổi sang script / After Effects nếu kết quả xấu | Người dùng: nhanh nhất để thử ý tưởng, không cần code |
