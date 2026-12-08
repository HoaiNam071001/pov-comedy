# Tạo hình chi tiết cho video 3D chất lượng cao

Khối hình trong [prototype](prototype/the-gioi-3d.html) chỉ để giữ chỗ cho logic POV và timeline. Nhân vật chất lượng cao dựng bằng công cụ 3D chuyên dụng, xuất `.glb` rồi thay vào cùng vị trí – POV và timeline giữ nguyên.

## Công cụ theo từng việc

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Concept / character sheet (ảnh) | **Codex** (tạo ảnh, gọi từ dòng lệnh) | Xem mục "Gọi Codex" bên dưới; ảnh lưu `media/images/characters/<id>_sheet_v1.png` |
| Phác hình nhanh | Meshy, Tripo, Hunyuan3D | Model thô từ character sheet; chưa đủ đẹp để quay cận, chỉ làm điểm bắt đầu |
| Điêu khắc, sửa lưới, UV | **Blender** (miễn phí) | ZBrush chỉ khi cần chi tiết rất sâu |
| Vật liệu (texture) | Blender; Substance Painter (trả phí) | Nhựa cũ, vải, kim loại trầy… |
| Gắn xương (rig) | Mixamo, AccuRIG; Rigify trong Blender | Rigify khi cần kiểm soát kỹ |
| Biểu cảm, khẩu hình | Shape keys trong Blender | Mắt chớp / nheo, miệng nói – phần quyết định độ hài |
| Chuyển động | Mocap từ video điện thoại (Rokoko Vision, Move AI…), chỉnh trong Cascadeur / Blender | Tự diễn rồi chuyển thành chuyển động 3D |
| Render | Blender Eevee (nhanh), Cycles (đẹp, chậm); Unreal Engine 5 (ánh sáng điện ảnh) | Eevee đủ cho phong cách hoạt hình |
| Nhân vật người nhanh | Character Creator (Reallusion, trả phí); MetaHuman (Unreal) | MetaHuman siêu thực, khó hợp phong cách hài hoạt hình |

Giá và gói miễn phí của các công cụ thay đổi – kiểm tra lại trước khi mua.

## Gọi Codex để sinh character sheet

Codex cài qua extension VS Code nên không có trong PATH; binary nằm trong thư mục extension:

```bash
C=$(ls -d ~/.vscode/extensions/openai.chatgpt-*/bin/macos-aarch64/codex | tail -1)
"$C" exec -m gpt-6-luna -c model_reasoning_effort=low -s workspace-write -C "$PWD" "<prompt>"
```

Dùng model tiết kiệm `gpt-6-luna` (mặc định `gpt-6.2-sol` đắt hơn, không cần cho việc chỉ gọi công cụ tạo ảnh). Xem danh sách model: `"$C" debug models`.

- Prompt: lấy `prompt` + `colors` + `personality` từ `data/characters/<id>.json`; yêu cầu sheet 4 góc nhìn + 4 biểu cảm, nền xám, không chữ, phong cách hoạt hình 3D chi tiết như Máy in già; chỉ cho ghi đúng một file đích.
- Một sheet mất vài phút. Ảnh nằm trong `media/` (local, không commit) – người dùng duyệt bằng mắt trước khi sang bước ảnh → 3D.
- Codex chỉ lo ảnh; dữ liệu và kiểm quy ước vẫn làm trong repo.

## Một model, hai phiên bản

| | Bản đầy đủ (render video) | Bản nhẹ (web / app) |
|---|---|---|
| Lưới | Nhiều chi tiết | Giảm lưới (decimate / LOD) |
| Texture | 4K | 1K, nén KTX2 |
| Nén | — | gltf-transform: Draco / Meshopt |
| Tên file | `<id>_v1.blend`, `<id>_v1_hi.glb` | `<id>_v1.glb` |

Cùng xương, cùng tên bone, cùng shape keys → chuyển động, timeline, POV dùng chung.

## Nhân vật mẫu đầu tiên: Máy in già

1. Meshy / Tripo ra model thô từ character sheet
2. Blender: sửa lưới, tỉ lệ, UV
3. Tô vật liệu: nhựa beige cũ, màn LCD, khay giấy
4. Biểu cảm: shape keys mắt (mở, nheo, chớp, trợn), đèn đỏ nhấp nháy, nắp mở
5. Render thử 10 giây bằng Eevee

**Xong khi:** quay cận vẫn đẹp, biểu cảm đọc được, có bản nhẹ thay vào prototype chạy mượt. Ghi lại số giờ đã làm để ước lượng cho các nhân vật sau.

## Thời gian và nhân lực

- Tự học Blender từ cơ bản đến sculpt + texture: khoảng 2–4 tuần nếu làm buổi tối.
- Phương án khác: thuê freelancer dựng 3–5 nhân vật mẫu, tự làm phần dựng cảnh và chuyển động.
