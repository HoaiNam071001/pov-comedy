# Cấu trúc thư mục

Monorepo (pnpm workspaces từ GĐ 4). Chia theo **vùng**, mỗi vùng một vai trò, phụ thuộc **một chiều**. `scripts/check-docs.mjs` kiểm quy tắc import khi có code.

```
pov-comedy/
├─ data/                 NỘI DUNG – nguồn sự thật (JSON, mỗi bản ghi một file)
│  ├─ world.json
│  ├─ locations/  characters/  scenarios/  videos/  assets/
├─ stories/              NỘI DUNG – kịch bản Markdown: stories/<tinh-huong>/pov-<nhan-vat>.md
├─ schemas/              NỘI DUNG – định nghĩa trường, enum, tham chiếu (schema.json)
├─ config/               Cấu hình chung (storage.json: local / r2)
├─ media/                FILE NẶNG – chỉ local, không commit (models, images, videos, audio, source)
│
├─ packages/             DÙNG CHUNG (shared) – GĐ 4+
│  ├─ schema/            types + zod từ schemas/, loadData(), resolveMedia()          ← không phụ thuộc gì
│  ├─ core/              logic thuần: timeline (poseAt, lineAt), pov, thời gian, toạ độ ← schema
│  ├─ world3d/           component R3F dùng lại: <World/>, <Character/>, <PovCamera/>, <TimeOfDaySky/> ← core, schema
│  ├─ ui/                design system Ghosthand: token, Button, Segmented, Inspector, Timeline… ← (không React-three)
│  ├─ i18n/              chuỗi giao diện vi / en
│  └─ config/            tsconfig, eslint, vitest dùng chung
│
├─ apps/                 ỨNG DỤNG – ghép packages, không chứa logic dùng chung
│  ├─ web/               GĐ 4 – Next.js: Thế giới, Trình phát POV, Nhân vật
│  ├─ studio/            GĐ 5 – Next.js + Supabase: nội bộ
│  └─ mobile/            GĐ 6 – Expo
│
├─ tools/                CÔNG CỤ PIPELINE – GĐ 1+
│  ├─ blender/           script Python cho Blender: kiểm quy ước asset, dựng / chuẩn hoá model, xuất glb hi / web
│  ├─ gltf/              gltf-transform: nén, giảm lưới, kiểm ngân sách
│  └─ media-browser/     trình xem media nội bộ (node server.mjs): xem ảnh / video, mở .blend bằng Blender, tab Kế hoạch
├─ scripts/              Script repo: validate.mjs, check-docs.mjs, session-status.sh, lib/
├─ docs/                 Tài liệu, prototype/, tasks/ (decisions, checks, log)
└─ .claude/              Skill + hook cho Claude Code
```

## Bên trong một app: chia theo module tính năng

```
apps/web/src/
├─ app/                  route (Next.js): chỉ ghép module, không logic
│  ├─ the-gioi/page.tsx
│  └─ tinh-huong/[id]/page.tsx
├─ modules/              mỗi tính năng một module, tự chứa
│  ├─ world-map/         bản đồ thế giới, chọn địa điểm, thanh giờ
│  ├─ pov-player/        trình phát POV, lưới 4 POV, đổi POV giữ mốc
│  ├─ timeline/          timeline nhiều track, đầu phát
│  ├─ outliner/          cây đối tượng
│  ├─ inspector/         bảng thuộc tính
│  ├─ characters/        hồ sơ nhân vật
│  └─ comments/          bình luận theo mốc (GĐ 6)
├─ shared/               chỉ dùng trong app này (layout, hook chung của app)
└─ store/                zustand: t, playing, location, povId, selection
```

Một module:

```
modules/pov-player/
├─ index.ts              API công khai duy nhất của module (export những gì nơi khác được dùng)
├─ components/           component chỉ hiển thị (nhận props)
├─ containers/           component nối store (gọi action, đọc selector)
├─ logic/                hàm thuần riêng của module + *.test.ts
└─ hooks.ts              hook nhỏ của module
```

## Quy tắc phụ thuộc (một chiều)

```
data / schemas ──▶ packages/schema ──▶ packages/core ──▶ packages/world3d ──▶ apps/*
                                   └──▶ packages/ui ───────────────────────▶ apps/*
```

| Vùng | Được import | Không được import |
|---|---|---|
| `packages/schema` | thư viện ngoài (zod) | mọi package / app khác |
| `packages/core` | `schema` | React, three, store, `world3d`, `ui`, `apps` |
| `packages/world3d` | `schema`, `core`, three / R3F | `ui`, `apps`, store của app |
| `packages/ui` | `i18n` | three / R3F, `core` logic, `apps` |
| `apps/*/modules/X` | packages, `shared/`, `store/`, `modules/Y` **qua `index.ts`** | file bên trong `modules/Y/…` (ngoài `index.ts`) |
| `apps/*/app/` (route) | `modules/*/index.ts`, `shared/` | `modules/*/components…` trực tiếp |
| `apps/A` | packages | `apps/B` |
| Mọi code | dữ liệu qua `packages/schema` (`loadData`) | đọc thẳng `data/*.json` bằng đường dẫn |

Hai app cần cùng một thứ → chuyển xuống `packages/`, không chép. Một module cần thứ của module khác → export qua `index.ts` của module đó, hoặc chuyển xuống `shared/` / `packages/`.

## Đặt tên

- Thư mục, file: `kebab-case` (`pov-player/`, `time-of-day.ts`); component React: `PascalCase.tsx`; test cạnh file: `*.test.ts`.
- Package: `@pov/schema`, `@pov/core`, `@pov/world3d`, `@pov/ui`, `@pov/i18n`.
- id dữ liệu: không dấu, `kebab-case`; asset: `<id>_v<n>[ _hi].glb`.

## Hiện trạng

- Đã có: `data/`, `stories/`, `schemas/`, `config/`, `media/` (local), `scripts/`, `docs/`, `.claude/`.
- `scripts/lib/media.mjs` sẽ chuyển vào `packages/schema` ở GĐ 4 (ghi trong lộ trình).
- `packages/`, `apps/`, `tools/` tạo khi bắt đầu giai đoạn cần đến – mỗi thư mục có `README.md` nói vai trò.
