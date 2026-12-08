# Tiêu chuẩn kỹ thuật (engineering-standards)

Nguồn: https://github.com/HoaiNam071001/engineering-standards (nhánh `main`). Không chép về repo – khi viết / review code từ GĐ 4, đọc file cần dùng bằng `gh api repos/HoaiNam071001/engineering-standards/contents/<đường-dẫn> -H 'Accept: application/vnd.github.raw'`. Chỉ đọc file cần cho việc đang làm.

**Thứ tự ưu tiên khi mâu thuẫn**: `CLAUDE.md` + `docs/tasks/decisions.md` của dự án > `stacks/<stack>/` > `core/`.

## Stack của dự án → file cần đọc

Dự án: TypeScript + React (R3F) trong pnpm monorepo, dữ liệu JSON kiểm bằng zod, chưa có backend.

| Việc | File chuẩn |
|---|---|
| Mọi code | `core/principles.md`, `core/naming.md`, `core/code-organization.md`, `core/error-handling.md` |
| TypeScript | `stacks/javascript/coding-style.md`, `stacks/typescript/coding-style.md`, `stacks/typescript/tooling.md` |
| React (web / studio) | `stacks/react/coding-style.md`, `stacks/react/components.md`, `architecture/frontend.md` |
| Monorepo, `packages/` | `architecture/monorepo.md` |
| Test | `core/testing.md` |
| Style / UI, a11y | `stacks/react/styling.md`, `core/accessibility.md` |
| Chữ giao diện | `core/i18n.md` |
| Thêm thư viện | `core/dependencies.md` |
| Hiệu năng | `core/performance.md` |
| Debug / báo "xong" | `core/debugging.md`, `process/definition-of-done.md` |
| Cấu hình AI (hook, skill) | `ai/*` |

Chưa cần: `stacks/nextjs`, `stacks/nodejs`, `stacks/go`, `architecture/backend|api-design|database|caching` (chưa có server).

## Chỗ dự án khác chuẩn (giữ theo dự án)

| Mục | Chuẩn | Dự án |
|---|---|---|
| Commit | Conventional Commits có scope, tiếng Anh | `feat: …` tiếng Việt, không scope (CLAUDE.md › Git) |
| Nhánh | `<type>/<ticket>-<mô-tả>` | `feat/…`, `data/…`, `fix/…` (không có ticket) |
| Hàm / component | hàm ≤ 50, component ≤ 250 dòng | hàm ≤ ~60, component ≤ ~150 JSX (chặt hơn ở component) |
| Server state | TanStack Query | Không áp dụng: dữ liệu là JSON tĩnh qua `@pov/schema` |
| Styling | Tailwind / token | Token Ghosthand (`docs/prototype`, CLAUDE.md › Quy ước UI) |
| Thời gian | – | Trạng thái cảnh là hàm thuần của `t` (CLAUDE.md › Quy tắc code) |
| Comment | tiếng Anh hoặc Việt | tiếng Việt, ngắn, nói *vì sao* |

## Chuẩn đã khớp sẵn (không cần bàn lại)

`strict` TS, không `any` (dùng `unknown` + zod), kiểm dữ liệu ở biên bằng zod, phụ thuộc một chiều + import qua `index.ts`, `apps` không import nhau, dùng lại trước khi viết mới, không TODO vô chủ.

## Bổ sung từ chuẩn (áp dụng từ GĐ 4)

- tsconfig bật thêm `noUncheckedIndexedAccess`; dùng `import type`.
- Không `enum` – dùng union literal hoặc `z.enum` + `z.infer`; type suy từ zod / hằng số, không viết tay hai nơi.
- Trạng thái dùng discriminated union (`{status:'loading'} | …`) + `assertNever`.
- Named export, không default export (trừ file framework yêu cầu); `catch` biến là `unknown`.
- Tên: boolean `is/has/can`, handler `handleX`, prop callback `onX`, hậu tố đơn vị (`timeoutMs`).
- Tắt rule lint chỉ kèm lý do: `// eslint-disable-next-line … -- lý do`.
- Mỗi màn hình đủ loading / error / empty; không đưa số / chuỗi lặp lại vào code, gom vào constants.
- Bug fix có test tái hiện (đỏ → xanh); báo "xong" theo `process/definition-of-done.md`.
