# POV Comedy

Series video hài **"một tình huống – nhiều góc nhìn"**: cùng một sự việc (ví dụ một buổi sáng thứ Hai ở công ty) được kể lại qua góc nhìn của từng nhân vật và đồ vật — nhân viên, quản lý, cái bàn, cái ghế, máy in... Mỗi video là một góc nhìn (POV). Người xem có thể chọn nhân vật/đồ vật để xem câu chuyện từ phía nó.

## Hướng đi đã chọn

- **Nhân vật dựng 3D làm "bản gốc"** để giữ hình dáng đồng nhất xuyên suốt series.
- **AI video** (image-to-video) dùng ảnh render từ 3D làm tham chiếu để ra video nhanh.
- **Chưa làm app ngay**: đăng TikTok / YouTube Shorts / Reels trước để kiểm chứng format, sau đó mới làm web chọn POV.

## Tài liệu

| File | Nội dung |
|---|---|
| [docs/01-phan-tich-cong-nghe.md](docs/01-phan-tich-cong-nghe.md) | Phân tích hướng sản xuất, dựng nhân vật, tạo video, lồng tiếng, web/app, lưu trữ, rủi ro |
| [docs/02-lo-trinh.md](docs/02-lo-trinh.md) | Lộ trình MVP và các giai đoạn tiếp theo |
| [docs/03-quy-trinh-san-xuat.md](docs/03-quy-trinh-san-xuat.md) | Quy trình làm một tập (từ kịch bản đến đăng) |
| [characters/_template/character-bible.md](characters/_template/character-bible.md) | Mẫu hồ sơ nhân vật |

## Cấu trúc thư mục

```
docs/          Tài liệu phân tích, lộ trình, quy trình
characters/    Hồ sơ từng nhân vật/đồ vật (bible, ảnh tham chiếu, file 3D)
scripts/       Kịch bản theo tình huống và theo POV
assets/        Bối cảnh, nhạc, hiệu ứng âm thanh (file lớn để trên cloud, chỉ lưu link)
```

> File 3D, video và âm thanh dung lượng lớn không nên commit trực tiếp — lưu trên Cloudflare R2 / S3 hoặc dùng Git LFS.
