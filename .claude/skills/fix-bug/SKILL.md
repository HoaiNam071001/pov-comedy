---
name: fix-bug
description: Sửa lỗi người dùng báo (vd "bị lỗi", "không chạy", "POV lệch", "tua bị nhảy", "model bị ngược", "validate đỏ", kiểm tra tay thất bại trong checks.md). Lỗi vặt đi đường nhanh; lỗi thường thì tìm nguyên nhân gốc, test tái hiện trước, sửa, rà chỗ cùng kiểu lỗi, ghi lại.
---

# Sửa lỗi

## 0. Chọn đường

**Lỗi vặt** = nhìn là thấy chỗ sai, sửa gọn 1–2 file, không đổi cấu trúc dữ liệu. Làm nhanh: định vị → sửa tận gốc → `grep` chỗ cùng mẫu → chạy kiểm tra → `log.md` một dòng → commit `fix: <triệu chứng> – <nguyên nhân>`.

Lỗi sâu hơn (nhiều file, đụng timeline / camera / dữ liệu, chưa chắc nguyên nhân) → đường thường dưới đây.

## 1. Hiểu đúng lỗi

- Ghi: làm gì → mong gì → thấy gì; trang / màn nào, máy tính hay điện thoại, trình duyệt, theme, mốc thời gian `t`, POV nào.
- Thiếu thông tin quyết định hướng sửa → hỏi một lần, gom câu hỏi.

## 2. Tìm nguyên nhân gốc, không vá triệu chứng

Nghi vấn hay gặp:

- **Tua / đổi POV lệch**: trạng thái cộng dồn theo khung hình thay vì hàm thuần của `t`; hai nơi tính `t` khác nhau.
- **Camera POV sai**: không lấy từ `pov_eye`; quên `updateMatrixWorld`; model chưa *Apply transforms*; trục / tỉ lệ asset sai quy ước.
- **Dữ liệu**: id sai / đổi id, tham chiếu tới bản ghi không tồn tại, đường dẫn tuyệt đối thay vì `media://`, file JSON chưa qua zod.
- **Hiệu năng / rò bộ nhớ**: tạo object trong `useFrame`, `setState` trong `useFrame`, không `dispose`, texture quá lớn.
- **Giao diện**: màu cứng ngoài token, chỉ thử một theme, bố cục vỡ ở điện thoại.

Không chắc → thêm log / test nhỏ để chứng minh, không đoán. Nói nguyên nhân cho người dùng 1–2 câu.

## 3. Test tái hiện trước khi sửa

- Logic thuần → `*.test.ts` đỏ trước, xanh sau. Dữ liệu → thêm ca vào `validate.mjs` nếu lỗi là loại validate lẽ ra phải bắt.
- Giao diện / 3D → chụp màn hình Playwright trước / sau nếu chạy được; không thì ghi mục thử tay vào `docs/tasks/checks.md`.

## 4. Sửa

- Sửa nhỏ nhất đúng chỗ gốc, theo lớp trong `CLAUDE.md`. Không kèm refactor không liên quan.
- `grep` cùng mẫu lỗi ở chỗ khác và sửa luôn.

## 5. Kiểm tra + ghi lại

- `node scripts/validate.mjs`, `node scripts/check-docs.mjs` (GĐ 4+: `pnpm -r typecheck && pnpm -r test && pnpm -r build`).
- Lỗi từ `checks.md` → để mục đó `[ ]` cho người dùng thử lại.
- `docs/tasks/log.md` một dòng (`>>`, ngày tuyệt đối, nguyên nhân, kết quả kiểm tra). Commit qua `wrap-up`.
