# Bản đồ tính năng

Điểm mấu chốt: **web 2D tương tác: người xem chọn địa điểm, giờ và POV; mỗi nhân vật / đồ vật có góc nhìn riêng (ảnh nền + khung hình theo POV).** Video motion-comic dựng sẵn dùng cho mạng xã hội. *(Bỏ 3D từ 2026-12-08; cách thể hiện POV chốt ở GĐ 2 / 4. Các dòng "✅ thử" bên dưới là của bản thử 3D cũ, tính lại khi làm.)*

## Người xem

| Tính năng | Mô tả | Công nghệ | GĐ |
|---|---|---|---|
| POV trực tiếp | Bấm đối tượng → nhìn qua mắt nó, kể cả đồ vật chưa có video | Khung POV theo dữ liệu | 4 ✅ thử |
| Lưới 4 POV | 2–4 góc nhìn chạy đồng bộ cùng lúc | Nhiều khung video / ảnh cạnh nhau | 4 ✅ thử |
| Timeline tình huống | Tua, phát / dừng, tốc độ; track theo từng nhân vật | zustand, dữ liệu `scenarios/*.json` | 4 ✅ thử |
| Bản đồ sống | Tua giờ trong ngày, ánh sáng, ai đang ở đâu | Phông nền theo khung giờ, dữ liệu `timeline` | 4 ✅ thử |
| Chế độ đạo diễn | Chọn khung hình, lưu, chia sẻ | URL state | 4 |
| Video render sẵn | Bản dựng sẵn, đồng bộ mốc với timeline | YouTube IFrame / Cloudflare Stream | 3–4 |
| Hồ sơ nhân vật | Tính cách, "nhật ký" đồ vật, các tập có mặt | `characters/*.json` | 4 |
| Easter egg, cameo | Chi tiết ẩn, huy hiệu khi tìm ra | `cameos[]`, Supabase | 6 |
| Âm thanh theo POV | Tiếng nhỏ / to theo khoảng cách tới nhân vật đang xem | Web Audio | 4 |

## Tương tác & cộng đồng

| Tính năng | Mô tả | Công nghệ | GĐ |
|---|---|---|---|
| Bình chọn | POV / tình huống tiếp theo | Supabase | 6 |
| Gửi ý tưởng | Đề xuất tình huống, đồ vật mới | Supabase + form | 6 |
| Bình luận theo mốc | Bình luận gắn giây + POV | Supabase realtime | 6 |
| Chia sẻ đúng đoạn | Link mở đúng địa điểm, giờ, POV, giây | URL `?loc=&t=&pov=` | 4 |
| Tạo meme | Chụp khung hình + chữ | `canvas.toBlob` | 6 |
| Xem chung | Nhiều người cùng xem, đồng bộ đầu phát | Supabase realtime | 6+ |

## Sáng tạo (về sau)

| Tính năng | Mô tả | Công nghệ |
|---|---|---|
| Tự lồng tiếng | Thu giọng thoại cho một POV | MediaRecorder |
| AI độc thoại | Chọn đồ vật → AI gợi ý độc thoại nội tâm | LLM API |
| Tự dựng tình huống | Kéo nhân vật vào cảnh, đặt timeline | Theatre.js |

## Studio (nội bộ)

| Tính năng | Mô tả | Công nghệ | GĐ |
|---|---|---|---|
| Viewer | Outliner, inspector, timeline nhiều track, status bar | React + zustand | 5 |
| Thư viện nhân vật | Pipeline 6 bước, trạng thái, file | Next.js + Supabase | 5 |
| Job AI | Ảnh, giọng, video qua API, theo dõi chi phí | Trigger.dev, Codex, fal.ai, ElevenLabs | 5 |
| Trình dựng timeline | Chỉnh timeline gốc, shot list | Theatre.js | 5 |
| Kiểm tra đồng nhất | So ảnh / video với character sheet | So ảnh / AI vision | 5 |
| Xuất bản đa nền tảng | Tự cắt bản dọc, phụ đề, lên lịch đăng | ffmpeg, API nền tảng | 5 |
| Phân tích | Tỉ lệ xem hết, tỉ lệ đổi POV, POV được xem nhiều | PostHog | 5 |

## Công nghệ nền cho web

- **Next.js + React + zustand** – ứng dụng, trạng thái: địa điểm, giờ, POV, đầu phát
- **Canvas / DOM + CSS / Web Animations** – cảnh 2D, pan / zoom, đổi biểu cảm (chốt ở GĐ 4)
- **Theatre.js** – hoạt cảnh theo timeline ngay trên web (tuỳ chọn)

## Giao diện

Theo phong cách Ghosthand: bảng Slate tối, một màu nhấn, màu theo nhóm đối tượng (Người / Đồ vật / Địa điểm / Camera), chữ số dạng mono, bố cục kiểu phần mềm (title bar, outliner, inspector, timeline, status bar).
