---
name: new-request
description: Người dùng đưa yêu cầu mới / đổi yêu cầu / ý tưởng tính năng (vd "thêm tính năng…", "muốn đổi…", "sau này cần…"). Đối chiếu lộ trình + quyết định đã chốt, ghi vào đúng chỗ, hỏi những gì cần chốt – trước khi làm.
---

# Nhận yêu cầu mới

Mục tiêu: không yêu cầu nào chỉ nằm trong chat; lộ trình luôn đúng ý người dùng.

## 1. Hiểu + đối chiếu

- Viết lại yêu cầu 1–2 câu theo kết quả người dùng muốn thấy (không phải cách làm).
- Đối chiếu: `docs/02-lo-trinh.md` (đã lên plan chưa, ở giai đoạn nào), `docs/06-tinh-nang.md` (đã có trong bản đồ tính năng chưa), `docs/tasks/decisions.md` (có mâu thuẫn điều đã chốt không), `docs/04-the-gioi-va-du-lieu.md` (đụng cấu trúc dữ liệu không).

## 2. Phân loại

| Loại | Làm gì |
|---|---|
| Sửa nhỏ trong giai đoạn đang làm | Thêm mục con `[ ]` vào giai đoạn đó (ghi *(người dùng yêu cầu YYYY-MM-DD)*) |
| Tính năng mới | Thêm dòng vào `docs/06-tinh-nang.md` (cột GĐ) + mục con vào giai đoạn phù hợp; đề xuất thứ tự |
| Đổi điều đã chốt | Nêu cái cũ, cái mới, hệ quả (dữ liệu / asset / code phải sửa). Người dùng đồng ý → sửa `decisions.md` (ghi *thay bởi*, ngày, lý do) |
| Đổi cấu trúc dữ liệu | Nêu trường thêm / đổi, file dữ liệu bị ảnh hưởng, có cần tăng `schemaVersion` + script chuyển đổi |
| Lỗi | Dùng skill `fix-bug` |

## 3. Chốt với người dùng

- Chỉ hỏi những gì đổi hướng làm (hành vi, UI, phạm vi, ưu tiên, phong cách hình), mỗi câu kèm khuyến nghị + lý do, gom vào một lần AskUserQuestion.
- Yêu cầu lớn → chia mục con làm được + kiểm tra được; nêu rủi ro (hiệu năng web 3D, chi phí AI, giấy phép asset).
- Người dùng chỉ đang lên ý tưởng / hỏi → không làm. Bảo làm luôn → chuyển sang `implement-step`.

## 4. Ghi lại

- Cập nhật `02-lo-trinh.md` / `06-tinh-nang.md`.
- `docs/tasks/log.md` thêm bằng `>>`: `- **YYYY-MM-DD** – Kế hoạch (người dùng yêu cầu): …`.
- Commit `docs: …` khi người dùng muốn commit.
