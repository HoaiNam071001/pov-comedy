# POV Comedy

Series video hài **"một tình huống – nhiều góc nhìn"**: cùng một sự việc (ví dụ một buổi sáng thứ Hai ở công ty) được kể lại qua góc nhìn của từng nhân vật và đồ vật — nhân viên, quản lý, cái bàn, cái ghế, máy in... Mỗi video là một góc nhìn (POV). Người xem có thể chọn nhân vật/đồ vật để xem câu chuyện từ phía nó.

## Hướng đi đã chọn

- **Nhân vật 2D từ character sheet** (hoạt hình chi tiết) làm "bản gốc" để giữ hình dáng đồng nhất; video dạng motion-comic. *(Bỏ hướng 3D từ 2026-12-08.)*
- **Chưa làm app ngay**: đăng TikTok / YouTube Shorts / Reels trước để kiểm chứng format, sau đó mới làm web chọn POV.

## Tài liệu

| File | Nội dung |
|---|---|
| [docs/01-phan-tich-cong-nghe.md](docs/01-phan-tich-cong-nghe.md) | Phân tích hướng sản xuất, dựng nhân vật, tạo video, lồng tiếng, web/app, lưu trữ, rủi ro |
| [docs/02-lo-trinh.md](docs/02-lo-trinh.md) | Lộ trình 7 giai đoạn, trạng thái, việc cần làm ngay |
| [docs/03-quy-trinh-san-xuat.md](docs/03-quy-trinh-san-xuat.md) | Quy trình làm một tập (từ kịch bản đến đăng) |
| [docs/kien-truc.html](docs/kien-truc.html) | Bộ sơ đồ tương tác: hệ thống, sản xuất, quy trình dev, repo, dữ liệu, lộ trình, giao diện (mở bằng trình duyệt) |
| [docs/04-the-gioi-va-du-lieu.md](docs/04-the-gioi-va-du-lieu.md) | Thế giới, mô hình dữ liệu, lưu trữ local → web, công cụ & kho asset |
| [docs/05-tao-hinh-dau-tien.md](docs/05-tao-hinh-dau-tien.md) | Các bước tạo hình nhân vật: sheet → tách nền → hồ sơ |
| [docs/06-tinh-nang.md](docs/06-tinh-nang.md) | Bản đồ tính năng người xem, cộng đồng, studio và công nghệ web |
| [docs/07-tao-hinh-chat-luong-cao.md](docs/07-tao-hinh-chat-luong-cao.md) | Sinh ảnh bằng Codex (Luna), giữ nhân vật nhất quán |
| [docs/08-cau-truc-thu-muc.md](docs/08-cau-truc-thu-muc.md) | Cấu trúc thư mục: nội dung, packages dùng chung, apps, modules, quy tắc import |
| [docs/09-tieu-chuan-ky-thuat.md](docs/09-tieu-chuan-ky-thuat.md) | Tiêu chuẩn kỹ thuật (engineering-standards): file nào áp dụng, chỗ dự án khác chuẩn |
| [docs/prototype/the-gioi-3d.html](docs/prototype/the-gioi-3d.html) | Bản mẫu giao diện cũ (token, bố cục); phần viewer 3D đã bỏ |
| [characters/_template/character-bible.md](characters/_template/character-bible.md) | Mẫu hồ sơ nhân vật |

## Cấu trúc thư mục

Chi tiết và quy tắc phụ thuộc: [docs/08-cau-truc-thu-muc.md](docs/08-cau-truc-thu-muc.md).

```
data/  stories/  schemas/  config/   Nội dung – dữ liệu JSON, kịch bản, schema, cấu hình
media/                               File nặng – chỉ local, không commit
packages/   (GĐ 4+)                  Dùng chung: schema, core, scene, ui, i18n, config
apps/       (GĐ 4+)                  Ứng dụng: web, studio, mobile (mỗi app chia modules/ theo tính năng)
tools/      (GĐ 1+)                  Xử lý ảnh (tách nền), media-browser
scripts/                             validate.mjs, check-docs.mjs, session-status.sh
docs/                                Tài liệu, prototype/, tasks/ (decisions, checks, log)
.claude/                             Quy tắc (CLAUDE.md), skill, hook cho Claude Code
```

## Quy tắc dự án

- [CLAUDE.md](CLAUDE.md) – quy tắc dữ liệu, asset 2D, code, UI, Git.
- [AGENTS.md](AGENTS.md) – cho Codex / agent khác: trỏ về CLAUDE.md, thứ tự đọc, ranh giới (nhánh riêng, không push).
- Skill trong `.claude/skills/`: `implement-step`, `new-request`, `add-character`, `add-scenario`, `add-asset`, `fix-bug`, `senior-review`, `wrap-up`.
- CI (`.github/workflows/ci.yml`): validate + check-docs mỗi push / PR.

## Lưu trữ

- **Bây giờ:** mọi thứ trên máy. `data/` commit lên Git, `media/` để local + backup ổ ngoài/Drive.
- **Sau này:** đẩy `media/` lên Cloudflare R2, đổi `config/storage.json` → `"active": "r2"`. Không sửa dữ liệu.
- Dữ liệu tham chiếu file bằng khoá `media://...`, không dùng đường dẫn tuyệt đối. Chi tiết: [docs/04](docs/04-the-gioi-va-du-lieu.md).

## Kiểm tra dữ liệu

```
node scripts/validate.mjs          # kiểm tra id, trường bắt buộc, tham chiếu
node scripts/validate.mjs --media  # liệt kê file media còn thiếu
node scripts/check-docs.mjs        # link tài liệu, file nặng, quy tắc import
```
