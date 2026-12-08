# Bản đồ tính năng

Điểm mấu chốt: **web 3D (three.js / React Three Fiber) dựng POV trực tiếp trong trình duyệt** – mọi nhân vật, đồ vật đều có camera riêng, không cần render sẵn từng video. Video render sẵn vẫn dùng cho mạng xã hội và người xem trên máy yếu.

Bản thử: [`prototype/the-gioi-3d.html`](prototype/the-gioi-3d.html) (mở bằng trình duyệt).

## Người xem

| Tính năng | Mô tả | Công nghệ | GĐ |
|---|---|---|---|
| POV trực tiếp | Bấm đối tượng → nhìn qua mắt nó, kể cả đồ vật chưa có video | R3F, camera gắn vào model | 4 ✅ thử |
| Lưới 4 POV | 2–4 góc nhìn chạy đồng bộ cùng lúc | Render nhiều viewport (scissor) | 4 ✅ thử |
| Timeline tình huống | Tua, phát / dừng, tốc độ; track theo từng nhân vật | zustand, dữ liệu `scenarios/*.json` | 4 ✅ thử |
| Bản đồ sống | Tua giờ trong ngày, ánh sáng, ai đang ở đâu | drei `Sky`, dữ liệu `timeline` | 4 ✅ thử |
| Chế độ đạo diễn | Đặt camera tự do, lưu góc máy, chia sẻ | drei `CameraControls`, URL state | 4 |
| Video render sẵn | Bản đẹp / máy yếu, đồng bộ mốc với 3D | YouTube IFrame / Cloudflare Stream | 3–4 |
| Hồ sơ nhân vật | Tính cách, "nhật ký" đồ vật, các tập có mặt | `characters/*.json` | 4 |
| Easter egg, cameo | Chi tiết ẩn, huy hiệu khi tìm ra | `cameos[]`, Supabase | 6 |
| Âm thanh 3D | Tiếng to nhỏ theo vị trí camera | Web Audio `PositionalAudio` | 4 |

## Tương tác & cộng đồng

| Tính năng | Mô tả | Công nghệ | GĐ |
|---|---|---|---|
| Bình chọn | POV / tình huống tiếp theo | Supabase | 6 |
| Gửi ý tưởng | Đề xuất tình huống, đồ vật mới | Supabase + form | 6 |
| Bình luận theo mốc | Bình luận gắn giây + POV | Supabase realtime | 6 |
| Chia sẻ đúng đoạn | Link mở đúng địa điểm, giờ, POV, giây | URL `?loc=&t=&pov=` | 4 |
| Tạo meme | Chụp khung hình 3D + chữ | `canvas.toBlob` | 6 |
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
| Viewer 3D | Outliner, inspector, timeline nhiều track, status bar | three.js / R3F | ✅ thử |
| Thư viện nhân vật | Pipeline 6 bước, trạng thái, file | Next.js + Supabase | 5 |
| Job AI | Ảnh, 3D, giọng, video qua API, theo dõi chi phí | Trigger.dev, fal.ai, Meshy, ElevenLabs | 5 |
| Trình dựng timeline | Chỉnh timeline gốc, shot list | Theatre.js | 5 |
| Kiểm tra đồng nhất | So render với character sheet | So ảnh / AI vision | 5 |
| Xuất bản đa nền tảng | Tự cắt bản dọc, phụ đề, lên lịch đăng | ffmpeg, API nền tảng | 5 |
| Phân tích | Tỉ lệ xem hết, tỉ lệ đổi POV, POV được xem nhiều | PostHog | 5 |

## Công nghệ nền cho web 3D

- **three.js / @react-three/fiber / @react-three/drei** – cảnh, camera, `useGLTF`, `Sky`, `Html`, `CameraControls`
- **@react-three/postprocessing** – bloom, viền chọn (outline), độ sâu trường ảnh
- **Theatre.js** – hoạt cảnh theo timeline ngay trên web
- **Mixamo → glTF animations** – chuyển động nhân vật
- **@react-three/rapier** – vật lý (giấy bay, đồ rơi)
- **gltf-transform** – nén model (Draco / Meshopt, KTX2)
- **zustand** – trạng thái: địa điểm, giờ, POV, đầu phát

## Giao diện

Theo phong cách Ghosthand: bảng Slate tối, một màu nhấn, màu theo nhóm đối tượng (Người / Đồ vật / Địa điểm / Camera), chữ số dạng mono, bố cục kiểu phần mềm (title bar, outliner, inspector, timeline, status bar).
