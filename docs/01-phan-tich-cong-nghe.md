# Phân tích công nghệ & các vấn đề liên quan

_Cập nhật: 12/2026. Công cụ AI thay đổi rất nhanh — nên kiểm tra lại giá và tính năng trước khi chốt._

> **Lưu ý (2026-12-08):** dự án đã **bỏ hướng 3D** (xem `docs/tasks/decisions.md`). Các phần nói về dựng 3D / Blender / rig (mục 2–3 và các ghi chú liên quan) là phân tích ban đầu, giữ để tham khảo; hướng đang làm là 2D motion-comic từ character sheet.

## 1. Ý tưởng cốt lõi

- Một tình huống, nhiều POV (kiểu "Rashomon" phiên bản hài công sở).
- Tiếng cười đến từ việc mỗi POV hé lộ điều mà các POV khác không biết (ví dụ: cái ghế biết sếp ngủ gật, máy in biết ai in tài liệu cá nhân).
- Xem một POV sẽ muốn xem POV khác → giữ chân người xem, dễ làm series.

## 2. Ba hướng sản xuất

| Hướng | Ưu | Nhược |
|---|---|---|
| 3D truyền thống (Blender, Unreal, Cascadeur) | Đồng nhất 100%, góc máy tự do | Cần biết rig + animation, mỗi video mất vài ngày |
| AI video thuần (Seedance, Veo, Kling...) | Rất nhanh | Nhân vật dễ "trôi" hình giữa các shot |
| **Lai: 3D làm tham chiếu + AI video** ✅ | Vừa đồng nhất vừa nhanh | Vẫn cần kiểm tra drift, tốn credit |

**Chọn hướng lai.** Độ đồng nhất đến từ bộ tham chiếu đã chốt (character sheet + ảnh render 3D) đi kèm mọi lần tạo video, không phải từ bản thân mô hình video.

## 3. Xây dựng nhân vật

1. **Thiết kế 2D**: vẽ tay hoặc tạo bằng AI ảnh. Chốt character sheet: trước / bên / sau + 4–6 biểu cảm.
2. **Ảnh → 3D**: Meshy, Tripo, Hunyuan3D (có bản mã nguồn mở), Rodin.
   - Meshy: đủ bộ image-to-3D, texture, remesh, auto-rig kèm chuyển động mẫu.
   - Tripo: xuất file sạch, có auto-rig, hỗ trợ nhiều ảnh đầu vào.
   - Hunyuan3D: lựa chọn miễn phí tốt.
   - Dùng nhiều ảnh góc khác nhau làm đầu vào sẽ cho hình học tốt hơn một ảnh.
3. **Chỉnh trong Blender** (miễn phí): sửa lưới, chất liệu, ánh sáng chuẩn; render bộ ảnh tham chiếu nhiều góc.
4. **Rig / animation** (nếu cần làm 3D trực tiếp): auto-rig của Meshy/Tripo, Mixamo.
5. **Đồ vật nhân hoá**: đặt quy tắc chung — mắt/miệng ở đâu, có tay chân không, biểu cảm thể hiện bằng gì. Đồ vật hình khối đơn giản giữ đồng nhất trong AI dễ hơn người.
6. **Character bible** cho mỗi nhân vật (xem `characters/_template`).

## 4. Tạo video

- **Storyboard** trước: mỗi video POV 30–90s, chia shot 5–10s.
- **Image-to-video** thay vì text-to-video: khung đầu cho AI biết rõ ngoại hình → đồng nhất hơn.
- Công cụ tham khảo: Seedance 2.x (reference-to-video), Veo 3.x, Kling 3.x; các nền tảng gộp nhiều model (Dreamina, Higgsfield, invideo...). Reallusion AI Studio có luồng "3D → video" dùng cảnh 3D làm chuyển động gốc.
- **Ngân sách**: thực tế trung bình ~3 lần tạo mới có 1 shot dùng được → tính credit theo hệ số này.
- **Góc máy là "joke"**: POV ghế quay từ dưới lên, POV màn hình nhìn thẳng vào mặt nhân viên, POV camera an ninh góc trên cao...
- **Dựng**: CapCut, DaVinci Resolve (miễn phí).

## 5. Lồng tiếng & âm thanh

- **AI TTS**: ElevenLabs có nhiều giọng tiếng Việt Bắc / Trung / Nam, có API. Mỗi nhân vật cố định một giọng (ghi voice ID vào bible).
- **Người thật lồng tiếng**: hài cần timing, nhấn nhá → giọng người thật thường buồn cười hơn. Phương án: người thật cho nhân vật chính, AI cho phụ; hoặc người thật thu rồi dùng voice changer để đồng nhất giọng nhân vật.
- **Lip-sync**: đồ vật miệng đơn giản dễ xử lý hơn người.
- **Nhạc nền, SFX**: chỉ dùng nguồn có giấy phép (thư viện royalty-free hoặc nhạc tạo bằng AI có quyền thương mại).
- **Phụ đề**: tự động bằng speech-to-text rồi soát lại.

## 6. Kịch bản

- Đây là phần quyết định thành bại — công nghệ chỉ phục vụ.
- Cấu trúc 1 tình huống → N POV; mỗi POV phải có "twist" riêng.
- Lập thư viện tình huống: đi làm muộn, họp online, deadline, tiệc cuối năm, sếp đi công tác...
- Có thể dùng LLM để brainstorm, nhưng chốt bằng người.

## 7. Web / App

**Giai đoạn 1 – không cần app**: đăng series trên TikTok, YouTube Shorts, Reels; đặt tên kiểu "Sáng thứ Hai – POV: Cái ghế"; dùng playlist để gom POV.

**Giai đoạn 2 – web**:
- Trình phát chọn POV: các POV cùng tình huống đồng bộ theo timeline, chuyển POV giữ nguyên mốc thời gian.
- Nâng cao: dựng văn phòng 3D tương tác (Three.js / React Three Fiber), bấm vào đồ vật → phát POV của nó. Tận dụng lại chính các model 3D.
- Stack gợi ý: Next.js, Supabase (Postgres + Auth + Storage).

**Giai đoạn 3 – app**: Flutter hoặc React Native.

## 8. Lưu trữ

| Loại | Nơi lưu |
|---|---|
| Video phát cho người xem | Cloudflare Stream / Mux / Bunny Stream (tự encode HLS, có CDN) |
| File 3D, ảnh tham chiếu, audio gốc | Cloudflare R2 hoặc AWS S3 (R2 không tính phí egress) |
| Tài liệu, kịch bản, bible | Repo GitHub này |
| Metadata (tình huống, POV, nhân vật) | Postgres (Supabase) |

Đặt tên có phiên bản: `nhanvien_A_v3.glb`, `ep01_pov-ghe_v2.mp4`. Luôn backup ít nhất 2 nơi.

## 9. Pháp lý & nội dung

- Đọc điều khoản sử dụng thương mại của từng công cụ AI (ảnh, 3D, video, giọng).
- Gắn nhãn nội dung AI theo quy định của TikTok / YouTube / Meta.
- Không clone giọng người thật khi chưa có đồng ý bằng văn bản.
- Không nhại công ty, thương hiệu hay người thật; tránh hài dựa trên khuôn mẫu xúc phạm.
- Nhạc, font, hình ảnh: chỉ dùng nguồn có giấy phép.

## 10. Rủi ro chính

- **Drift nhân vật** → cần bước QC so với character sheet trước khi đăng.
- **Chi phí credit AI** tăng nhanh → theo dõi chi phí / tập.
- **Hài không "vào"** → test nhanh nhiều tình huống ngắn trước khi đầu tư sâu.
- **Phụ thuộc nền tảng AI** (đổi giá, đổi model) → giữ asset 3D gốc để có thể chuyển công cụ.
