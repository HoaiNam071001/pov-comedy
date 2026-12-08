# Tạo ảnh bằng Codex (Luna)

Mọi tác vụ hình ảnh – character sheet, biểu cảm thêm, phông nền – giao cho Codex model `gpt-6-luna`. Tách nền thì dùng `tools/images/cut_sheet.py` (rembg, chạy local, không cần Codex).

## Công cụ theo từng việc

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Character sheet, biểu cảm thêm, phông nền | **Codex** (tạo ảnh, gọi từ dòng lệnh) | Lưu vào `media/images/…` |
| Tách nền | `tools/images/cut_sheet.py` (rembg) | PNG trong suốt |
| Chỉnh tay | Krita / Photoshop | Khi ảnh sinh có lỗi nhỏ |
| Giọng | ElevenLabs (chính), micro thật cho vai chính | Xem `decisions.md` |
| Dựng video | Chốt ở GĐ 3 | CapCut / After Effects / script |

Giá và gói miễn phí các công cụ thay đổi – kiểm tra lại trước khi mua.

## Gọi Codex

Codex cài qua extension VS Code nên không có trong PATH; binary nằm trong thư mục extension:

```bash
C=$(ls -d ~/.vscode/extensions/openai.chatgpt-*/bin/macos-aarch64/codex | tail -1)
"$C" exec -m gpt-6-luna -c model_reasoning_effort=low -s workspace-write -C "$PWD" "<prompt>"
```

Dùng `gpt-6-luna` (mặc định `gpt-6.2-sol` đắt hơn, không cần cho việc gọi công cụ tạo ảnh). Danh sách model: `"$C" debug models`.

- Prompt: lấy `prompt` + `colors` + `personality` từ `data/characters/<id>.json`, kèm câu phong cách chung; chỉ cho ghi đúng một file đích.
- Sheet: 4 góc nhìn + 4 biểu cảm, nền xám phẳng, không chữ. Một sheet mất vài phút.
- Ảnh nằm trong `media/` (local, không commit) – người dùng duyệt bằng mắt trước khi tách nền.
- Codex chỉ lo ảnh; dữ liệu và kiểm quy ước vẫn làm trong repo.

## Giữ nhân vật nhất quán

- Luôn đưa ảnh sheet (hoặc ảnh tách) của nhân vật làm tham chiếu khi sinh ảnh mới, kèm câu "same character as the reference image".
- Nền phẳng một màu để tách nền sạch.
- Ảnh sinh mới lệch phong cách / trang phục so với sheet → sinh lại, không đưa vào hồ sơ.
