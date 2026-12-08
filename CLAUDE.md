# POV Comedy

Series video hài "một tình huống – nhiều góc nhìn" dựng bằng nhân vật 3D, kèm web/app xem thế giới 3D và chọn POV. Dữ liệu JSON là nguồn gốc; file nặng ở `media/` (local, không commit).

## Bắt đầu mỗi session

1. Trạng thái hiện tại (bảng giai đoạn + việc chờ thử tay) được hook SessionStart chèn sẵn (`scripts/session-status.sh`) – không cần đọc cả `docs/02-lo-trinh.md`, chỉ mở phần giai đoạn đang làm.
2. Cần hiểu hệ thống → `docs/kien-truc.html` (sơ đồ) / `docs/04-the-gioi-va-du-lieu.md` (dữ liệu, lưu trữ) trước khi mở code.
3. Tài liệu khác chỉ mở khi cần: `docs/tasks/decisions.md` (đã chốt – không bàn lại), `docs/tasks/checks.md` (chờ người dùng thử tay), `docs/06-tinh-nang.md` (bản đồ tính năng), `docs/07-tao-hinh-chat-luong-cao.md` (asset 3D). **Không đọc `docs/tasks/log.md`** – chỉ thêm dòng bằng `>>`.
4. **Skill dự án** (`.claude/skills/`): `implement-step` (làm việc theo lộ trình), `new-request` (yêu cầu mới → ghi plan, hỏi chốt trước khi code), `add-character`, `add-scenario`, `add-asset` (thêm dữ liệu đúng chuẩn), `fix-bug`, `senior-review` (review diff trước commit), `wrap-up` (kiểm tra + tài liệu + commit).
5. Cấu trúc thư mục + quy tắc import giữa các vùng: `docs/08-cau-truc-thu-muc.md` – đọc trước khi tạo file / thư mục mới.
6. Người dùng trao đổi bằng **tiếng Việt** – trả lời, comment, UI, tài liệu tiếng Việt; tên biến / hàm / id tiếng Anh hoặc không dấu.

## Lệnh

```bash
node scripts/validate.mjs           # dữ liệu: id, trường bắt buộc, tham chiếu (phải 0 lỗi)
node scripts/validate.mjs --media   # liệt kê file media còn thiếu trong media/
node scripts/check-docs.mjs         # link tài liệu, file quá dài, file nặng / media lỡ commit, quy tắc import giữa vùng (phải 0 lỗi)
# Từ GĐ 4 (khi có apps/, packages/):
pnpm -r typecheck && pnpm -r test && pnpm -r build
```

CI (`.github/workflows/ci.yml`) chạy các lệnh trên cho mỗi push / PR. Không merge khi CI đỏ.

## Cấu trúc thư mục

Chi tiết + quy tắc import: **`docs/08-cau-truc-thu-muc.md`**. Tóm tắt:

- **Nội dung**: `data/` (JSON nguồn sự thật), `stories/` (kịch bản), `schemas/`, `config/`; **file nặng**: `media/` (local).
- **Dùng chung** `packages/` (GĐ 4+): `schema` (types + zod + loadData) → `core` (logic thuần: timeline, POV) → `world3d` (component R3F); `ui` (design system), `i18n`, `config`.
- **Ứng dụng** `apps/`: `web`, `studio`, `mobile` – chỉ ghép packages. Trong app: `app/` (route) → `modules/<tính-năng>/` (`index.ts` là API công khai duy nhất, `components/`, `containers/`, `logic/`) → `shared/`, `store/`.
- **Công cụ**: `tools/` (Blender, gltf), `scripts/` (repo), `docs/`.
- Phụ thuộc **một chiều**; module khác chỉ dùng qua `index.ts`; app không import app; không đọc thẳng `data/*.json` ngoài `@pov/schema`. `check-docs.mjs` báo lỗi khi vi phạm.

## Quy tắc dữ liệu

- **JSON trong `data/` là nguồn sự thật** cho video, web, app, studio. Không hard-code nhân vật / tình huống / thoại trong code – đọc từ dữ liệu.
- Mỗi bản ghi một file, **tên file = `id`**. id: chữ thường không dấu, `-` / `_` (`may-in-01`). Đã tạo thì **không đổi id**.
- Tham chiếu giữa bản ghi chỉ bằng `id`. Thêm loại / trường mới → sửa `schemas/schema.json` trước, rồi dữ liệu, rồi code đọc nó.
- File nặng chỉ trỏ bằng khoá `media://<đường dẫn>`; không bao giờ đường dẫn tuyệt đối hay URL CDN trong dữ liệu. Đổi nơi lưu = sửa `config/storage.json`.
- Mọi asset tải từ ngoài phải có `data/assets/<id>.json` với `source`, `license`, `commercialUse`.
- Đổi cấu trúc dữ liệu → tăng `schemaVersion` + viết script chuyển đổi, không để hai kiểu cùng tồn tại.

## Quy tắc asset 3D

- Đơn vị **1 = 1 mét**, trục **Y lên**, nhân vật nhìn về **+Z**, gốc toạ độ ở **chân** (giữa hai bàn chân), đã *Apply transforms* trước khi xuất.
- Tên file `<id>_v<n>.blend` (nguồn), `<id>_v<n>_hi.glb` (render), `<id>_v<n>.glb` (web, nén gltf-transform). Bản hi và bản web **cùng xương, cùng tên bone, cùng shape keys**.
- Xương theo tên Mixamo (`mixamorig:Hips`…) cho người; đồ vật có bone `root` + bone riêng cho bộ phận động (`lid`, `eye_L`, `eye_R`).
- Shape keys cố định (thiếu thì bỏ, không đặt tên khác): `eyes_blink`, `eyes_squint`, `eyes_wide`, `mouth_open`, `mouth_smile`, `mouth_frown`, `brow_angry`, `brow_sad`.
- Mỗi nhân vật có **điểm mắt POV**: empty tên `pov_eye` (vị trí + hướng nhìn) – web / render đặt camera POV từ điểm này, không tự đoán toạ độ trong code.
- Ngân sách web: một nhân vật ≤ 20k tam giác, texture 1K; cả cảnh `world-web` ≤ ~10 MB.

## Quy tắc code (web / app / studio – từ GĐ 4)

Mục tiêu: thêm tính năng chỉ phải đụng đúng chỗ, và tua / đổi POV không bao giờ lệch.

- **Thời gian là nguồn duy nhất.** Mọi trạng thái cảnh (vị trí, biểu cảm, phụ đề, ánh sáng) là **hàm thuần của `t`** (`poseAt(t)`, `lineAt(povId, t)`), không cộng dồn qua từng khung hình. Nhờ vậy tua, đổi POV, lưới 4 POV, chia sẻ link `?t=` luôn khớp.
- **Ba lớp, phụ thuộc một chiều** logic thuần ← store ← component:
  1. *Logic thuần* (`packages/schema`, `packages/*/src/logic/`): không React, không three, không store; có test `*.test.ts` cạnh file.
  2. *Store* (zustand): `t`, `playing`, `location`, `povId`, `selection`. Chỉ store mới đổi state; component gọi action.
  3. *Component*: phần **chỉ hiển thị** (nhận props) tách khỏi phần **nối store**, để màn mẫu và app thật dùng chung.
- **Kiểm dữ liệu ở biên**: mọi JSON đọc vào đi qua `zod` (`packages/schema`); lỗi báo rõ file + trường, không để `undefined` chạy vào cảnh 3D.
- **React Three Fiber**:
  - Không `setState` trong `useFrame`; thay đổi mỗi khung qua `ref`.
  - Không tạo `new Vector3()` / geometry / material trong `useFrame` hoặc trong render – tạo một lần (`useMemo`) rồi dùng lại.
  - Model qua `useGLTF` + `useGLTF.preload`; bọc `Suspense` có fallback; dọn `dispose` khi bỏ texture / geometry tự tạo.
  - Camera POV lấy từ `pov_eye` trong model + `fov` trong dữ liệu.
- **Một file một việc**: nhắm ≤ ~300 dòng / file, component ≤ ~150 dòng JSX, hàm ≤ ~60 dòng. Gần ngưỡng → **tách trước** rồi mới thêm. `check-docs.mjs` cảnh báo file > 300 dòng.
- **TypeScript `strict`**, không `any` (dùng `unknown` + zod). Không tắt lint bằng comment trừ khi ghi lý do.
- **Dùng lại trước khi viết mới**: hai chỗ cần cùng một thứ → đưa vào `packages/ui` / `packages/schema`, không chép.
- **Không code chết, không TODO vô chủ**: cầu nối tạm phải ghi giai đoạn sẽ xoá trong `docs/02-lo-trinh.md`.
- Chữ giao diện gom trong file i18n (`vi.ts`), không rải trong component. Comment tiếng Việt, ngắn, nói *vì sao*.
- Dữ liệu giả chỉ ở `demo/`; prototype (`docs/prototype/`) là bản thử, không import vào app thật.

## Quy ước UI

Theo phong cách **Ghosthand** (`HoaiNam071001/ghosthand` › `design/DESIGN.md`) – xem bản áp dụng ở `docs/prototype/the-gioi-3d.html`.

- Theme tối = bảng **Slate** (`bg #171B22` → `surface #222833` → `field #2E3644` → `raised #3D4759`), theme sáng như Ghosthand. Đặt `data-theme` trên `<html>`.
- **Một màu nhấn** (`accent` `#60A5FA` tối / `#4F6BED` sáng) chỉ cho trạng thái: đang chọn, đang phát, nút chính. Chữ trên nền accent dùng `on-accent`.
- **Màu theo nhóm đối tượng** chỉ ở ô icon, chấm, khối timeline: Người `#8EA8FF`, Đồ vật `#F2B24D`, Địa điểm `#5FD3C4`, Camera `#B9A4FF`, Sự kiện `#F28BB8` (bản sáng: xem prototype).
- Font: Plus Jakarta Sans (chữ), JetBrains Mono (**số, thời gian, toạ độ, id, đường dẫn**). Gradient chỉ ở nút chính.
- Bố cục kiểu phần mềm: title bar, outliner, khung nhìn, inspector, timeline, status bar. Không màu cứng ngoài token, nút ≥ 32 px (≥ 44 px trên điện thoại), có trạng thái rỗng / đang tải / lỗi.

## Git

- Nhánh `main` luôn chạy được. Việc lớn → nhánh `feat/…`, `data/…`, `fix/…`.
- Commit tiếng Việt: `feat: …`, `fix: <triệu chứng> – <nguyên nhân>`, `data: …` (thêm / sửa dữ liệu), `asset: …` (cập nhật danh mục asset), `docs: …`, `refactor: …`.
- Không commit `media/`, file > 5 MB, `.env*`, khoá API.
