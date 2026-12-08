# AGENTS.md – hướng dẫn cho Codex và agent khác

Dự án dùng chung một bộ quy tắc cho mọi agent. **Nguồn quy tắc là [CLAUDE.md](CLAUDE.md)** – đọc hết file đó trước khi làm; file này chỉ thêm phần riêng cho agent không phải Claude Code. Khi hai file lệch nhau, theo `CLAUDE.md`.

## Đọc gì trước

1. [CLAUDE.md](CLAUDE.md) – dữ liệu, asset 2D, code, UI, Git.
2. [docs/02-lo-trinh.md](docs/02-lo-trinh.md) – bảng trạng thái ở đầu file + phần giai đoạn đang làm. Chỉ làm việc thuộc giai đoạn hiện tại hoặc việc người giao ghi rõ.
3. [docs/08-cau-truc-thu-muc.md](docs/08-cau-truc-thu-muc.md) – trước khi tạo file / thư mục mới.
4. [docs/tasks/decisions.md](docs/tasks/decisions.md) – đã chốt, không làm ngược.
5. Làm UI → xem bản mẫu [docs/prototype/the-gioi-3d.html](docs/prototype/the-gioi-3d.html) (token Slate, một màu nhấn, font, bố cục; phần 3D đã bỏ).

**Không đọc `docs/tasks/log.md`** (dài, chỉ thêm dòng cuối bằng `>>`).

## Quy trình

Các quy trình chi tiết nằm ở `.claude/skills/<tên>/SKILL.md` – đọc file tương ứng như một checklist:

| Việc | Đọc |
|---|---|
| Làm một mục trong lộ trình | `.claude/skills/implement-step/SKILL.md` |
| Sửa lỗi | `.claude/skills/fix-bug/SKILL.md` |
| Thêm nhân vật / tình huống / asset | `add-character`, `add-scenario`, `add-asset` |
| Review trước khi xong | `.claude/skills/senior-review/SKILL.md` |
| Chốt việc | `.claude/skills/wrap-up/SKILL.md` |

## Ranh giới

- Làm trên nhánh `feat/…` / `fix/…`, **không commit thẳng `main`**, không push, không merge – để người giao review.
- Không đổi id dữ liệu, không sửa `schemas/schema.json` hay `decisions.md` nếu không được giao rõ.
- Không đụng `media/`, `.env*`, `.claude/settings*`.
- Gặp việc cần chọn hướng (đổi lộ trình, thêm thư viện, đổi kiến trúc) → dừng, ghi câu hỏi vào báo cáo, không tự quyết.

## Xong khi

```bash
node scripts/validate.mjs        # 0 lỗi
node scripts/check-docs.mjs      # 0 lỗi
pnpm -r typecheck && pnpm -r test && pnpm -r build   # khi đã có apps/, packages/
```

Báo cáo cuối (tiếng Việt): đã sửa file nào, lệnh kiểm tra nào chạy và kết quả thật, việc cần người thử tay, câu hỏi còn mở.
