---
name: implement-step
description: Làm một việc / mục con theo lộ trình docs/02-lo-trinh.md (vd "làm tiếp", "làm GĐ 1", "làm mục CI", "tiếp tục plan"). Nạp đúng ngữ cảnh, lập kế hoạch nhỏ, làm theo lớp, kiểm tra, cập nhật tài liệu, commit.
---

# Làm việc theo lộ trình

## 1. Nạp ngữ cảnh (đọc ít, đúng chỗ)

1. Trạng thái hiện tại đã có sẵn đầu session nhờ hook. Người dùng nêu việc khác thì theo người dùng.
2. Chỉ mở phần giai đoạn đang làm trong `docs/02-lo-trinh.md`.
3. Hiểu hệ thống: `docs/kien-truc.html` (sơ đồ), `docs/04-the-gioi-va-du-lieu.md` (dữ liệu). Chỉ mở code / dữ liệu những chỗ liên quan.
4. `docs/tasks/decisions.md` khi việc đụng điều đã chốt – không bàn lại.

## 2. Lập kế hoạch trước khi làm

- Liệt kê mục con `[ ]` sẽ làm trong lượt này (mỗi mục làm xong và kiểm tra được). Mục mơ hồ → thêm mục con rõ hơn vào `02-lo-trinh.md` trước.
- Lựa chọn ảnh hưởng người dùng (UI, hành vi, định dạng dữ liệu, phong cách hình) mà lộ trình / decisions chưa nói → hỏi người dùng (AskUserQuestion, có khuyến nghị). Chi tiết kỹ thuật thì tự chọn, ghi lý do ngắn.
- Thêm nhân vật / tình huống / asset → dùng skill `add-character` / `add-scenario` / `add-asset`.

## 3. Làm theo thứ tự lớp

1. **Schema** (`schemas/schema.json`; GĐ 4+: `packages/schema` zod) – trường mới khai báo trước.
2. **Dữ liệu** (`data/…`) – sửa theo schema, chạy `node scripts/validate.mjs`.
3. **Logic thuần** (GĐ 4+) + `*.test.ts` cạnh file. Trạng thái cảnh là hàm thuần của `t`.
4. **Store** – chỉ store đổi state.
5. **Component** – phần chỉ hiển thị tách khỏi phần nối store; UI theo *Quy ước UI* trong `CLAUDE.md`.

Trong lúc làm: mục con xong là tick `[x]` ngay; việc phát sinh thành mục con mới.

## 4. Kiểm tra (bắt buộc, báo kết quả thật)

```bash
node scripts/validate.mjs
node scripts/check-docs.mjs
# GĐ 4+: pnpm -r typecheck && pnpm -r test && pnpm -r build
```

Lỗi thì sửa đến khi qua; không qua được thì báo người dùng kèm output. Giao diện / cảnh: mở trang xem thử (cả theme sáng và tối nếu có), chụp màn hình bằng Playwright nếu chạy được, đọc lỗi console. Việc cần người dùng thử tay (máy thật, điện thoại, Blender) → ghi vào `docs/tasks/checks.md`.

Sau đó chạy skill `senior-review` trên diff và sửa những gì nó tìm thấy.

## 5. Chốt

Dùng skill `wrap-up`.
