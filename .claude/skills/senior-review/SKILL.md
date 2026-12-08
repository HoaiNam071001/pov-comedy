---
name: senior-review
description: Tự review diff hiện tại theo chuẩn senior của dự án trước khi commit (hoặc khi người dùng nói "review", "rà code", "kiểm tra chất lượng"). Đúng / an toàn trước, rồi dữ liệu, kiến trúc, hiệu năng 3D, test, UI. Sửa luôn chỗ rõ ràng, hỏi chỗ cần người dùng chọn.
---

# Review kiểu senior

Phạm vi: `git diff` + `git diff --cached` + file mới chưa track. Đọc diff trước, chỉ mở file đầy đủ khi cần. Báo theo mức **phải sửa** → **nên sửa** → **gợi ý**; mỗi ý có `file:dòng` + tình huống cụ thể gây lỗi. Không báo ý "có thể" không có kịch bản lỗi.

## 1. Đúng & an toàn (phải sửa)

- Nhánh lỗi: lỗi bị nuốt, `await` thiếu, `undefined` chạy vào cảnh 3D, mảng rỗng vs thiếu trường.
- Không lộ bí mật: khoá API, `.env`, token không nằm trong code / dữ liệu / commit.
- Không commit `media/`, file > 5 MB, file build.
- Dữ liệu người dùng / URL (`?t=`, `?pov=`) được kiểm trước khi dùng; nội dung từ dữ liệu chèn vào HTML phải escape.

## 2. Dữ liệu (phải sửa)

- Bản ghi mới / sửa: tên file = id, id không đổi, tham chiếu tồn tại, khoá `media://` (không đường dẫn tuyệt đối), `schemaVersion`.
- Trường mới đã có trong `schemas/schema.json` (GĐ 4+: zod) trước khi dùng.
- Asset ngoài có bản ghi `data/assets/` với giấy phép.
- `node scripts/validate.mjs` sạch.

## 3. Kiến trúc (nên sửa)

- Trạng thái cảnh là hàm thuần của `t` – không cộng dồn theo khung hình.
- Đúng lớp: logic thuần không import React / three / store; component không tự đổi state chung.
- Một file một việc: diff đưa file vượt ~300 dòng hoặc thêm tính năng thứ hai vào một file → **phải sửa** (tách). Hàm > ~60 dòng nhiều nhánh → tách có tên.
- Không hard-code nhân vật / thoại / toạ độ POV trong code – lấy từ dữ liệu / `pov_eye`.
- Dùng lại thành phần sẵn có; hai chỗ giống nhau → gom. Không code chết, không TODO vô chủ.

## 4. Hiệu năng 3D (nên sửa)

- Không `new` object / geometry / material trong `useFrame` hay render; không `setState` trong `useFrame`.
- `dispose` texture / geometry tự tạo; model qua `useGLTF` + preload; `Suspense` có fallback.
- Ngân sách: nhân vật web ≤ 20k tam giác, texture 1K, cảnh ≤ ~10 MB; số đèn có bóng tối thiểu.

## 5. Test (phải có cho logic mới)

- Logic thuần mới / sửa → `*.test.ts` có ca biên: `t` = 0, cuối, ngoài khoảng, POV không tồn tại, dữ liệu thiếu trường.
- Sửa lỗi → có test đỏ trước khi sửa (hoặc mục thử tay trong `checks.md` nếu không test được).

## 6. UI & văn bản (gợi ý / nên sửa)

- Token theo *Quy ước UI* (`CLAUDE.md`): không màu cứng, một màu nhấn chỉ cho trạng thái, số / thời gian / id dùng mono, xem cả theme sáng + tối và điện thoại.
- Trạng thái rỗng / đang tải / lỗi; nút ≥ 32 px (44 px trên điện thoại); focus bàn phím thấy được; phím tắt không đụng nhau.
- Chữ giao diện tiếng Việt qua i18n; comment tiếng Việt ngắn nói *vì sao*.

## 7. Kết thúc

Chạy `node scripts/validate.mjs`, `node scripts/check-docs.mjs` (GĐ 4+: `pnpm -r typecheck && pnpm -r test && pnpm -r build`). Sửa ý *phải sửa* / *nên sửa* rõ ràng; ý cần đánh đổi → liệt kê cho người dùng chọn. Báo tóm tắt: đã sửa gì, còn gì.
