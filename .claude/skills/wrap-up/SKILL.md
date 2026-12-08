---
name: wrap-up
description: Chốt việc trước khi commit / kết thúc session (vd "commit", "chốt", "xong rồi", "đẩy lên"): chạy kiểm tra, đồng bộ tài liệu (lộ trình, checks, log, README), commit theo quy ước.
---

# Chốt việc

## 1. Kiểm tra

```bash
node scripts/validate.mjs
node scripts/check-docs.mjs
# GĐ 4+: pnpm -r typecheck && pnpm -r test && pnpm -r build
```

Không xanh thì dừng, báo người dùng kèm output – không commit đỏ trừ khi người dùng bảo.

## 2. Đồng bộ tài liệu

- [ ] `docs/02-lo-trinh.md`: mục con xong đã `[x]`; bảng trạng thái giai đoạn đúng (✅ Xong / ▶ Đang làm / Chờ). Việc phát sinh đã thành mục con, không chỉ nằm trong chat.
- [ ] Việc cần người dùng thử tay → `docs/tasks/checks.md` (mới nhất ở trên).
- [ ] `docs/tasks/log.md`: **thêm bằng `>>`, không đọc / sửa cả file** – `- **YYYY-MM-DD** – <việc>. <kiểm tra: lệnh nào OK / chưa thử tay>.`
- [ ] Người dùng vừa chốt điều gì → `docs/tasks/decisions.md`.
- [ ] Tính năng đổi trạng thái / thêm → `docs/06-tinh-nang.md`.
- [ ] Thêm / xoá / đổi tên tài liệu → mục lục trong `README.md`.
- [ ] Đổi kiến trúc (lớp, công nghệ, luồng dữ liệu) → `docs/kien-truc.html` và `CLAUDE.md`.

## 3. Commit (khi người dùng yêu cầu / đã cho phép)

- `git status` + `git diff --stat`: đúng file, không có `media/`, file > 5 MB, `.env`, file build.
- Message tiếng Việt: `feat: …`, `fix: <triệu chứng> – <nguyên nhân>`, `data: …`, `asset: …`, `docs: …`, `refactor: …`; thân liệt kê ý chính nếu cần.
- Đang ở `main` và thay đổi lớn → hỏi có muốn tạo nhánh không.

## 4. Báo người dùng

Ngắn: đã xong gì, kiểm tra nào đã chạy (kết quả thật), việc chờ họ thử tay, bước tiếp theo.
