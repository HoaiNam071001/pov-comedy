# Việc chờ thử tay

Mới nhất ở trên. Người dùng thử xong → tick `[x]` + ghi `log.md`. Script `session-status.sh` đếm các mục `[ ]`.

## Giọng đọc thử GĐ 1 · `media/audio/voices/<id>/`

- [x] Nghe 12 file `<id>_voicetest_<1-3>_v1.mp3` (Edge TTS, chỉ có 2 giọng `vi-VN`, khác nhau bằng tốc độ + cao độ): mỗi nhân vật có nhận ra được không, giọng nào cần đổi. Sinh lại: `python3 tools/audio/voice_test.py <id>` (cần `pip install edge-tts`)

## Biểu cảm thêm GĐ 1 · `media/images/characters/<id>/`

- [x] Xem lại `ghe-xoay_smug_v1.png` và `ghe-xoay_weary_v1.png` (cắt từ bản gốc Codex vì bản chép sang `_new/` hỏng) – đúng ảnh đã duyệt, hợp phong cách sheet
- [x] Mở `docs/kien-truc.html` bằng trình duyệt (sáng + tối): bấm thử vài khối, không lỗi console

## Character sheet GĐ 1 · `media/images/characters/`

- [x] Duyệt 4 sheet (Máy in già, Sếp Hùng, Minh, Ghế xoay): đủ 4 góc + 4 biểu cảm, cùng phong cách, không chữ lẫn
- [x] Chép `media/images/compare/luna/ghe-xoay_sheet.png` → `media/images/characters/ghe-xoay_sheet_v1.png` (Claude bị chặn ghi `media/`)
- [x] GĐ 3: Duyệt storyboard 3 POV trong stories/sang-thu-hai/storyboard-*.md (cổng 1) trước khi dựng
- [ ] GĐ 3: Xem 3 animatic ở `media/videos/animatic/sang-thu-hai_pov-*_animatic_v1.mp4` (nhịp, bố cục, phụ đề, thứ tự thông tin) – duyệt cổng 2 hoặc ghi shot cần sửa
