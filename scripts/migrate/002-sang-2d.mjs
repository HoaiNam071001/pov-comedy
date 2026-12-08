#!/usr/bin/env node
// Chuyển dữ liệu schemaVersion 1 → 2 (bỏ 3D, dùng ảnh 2D tách từ character sheet).
// Chạy một lần: node scripts/migrate/002-sang-2d.mjs   (chạy lại an toàn: bản ghi đã v2 thì bỏ qua)
import { readFileSync, writeFileSync, readdirSync, existsSync, renameSync, unlinkSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const data = (...p) => join(root, 'data', ...p);
const readJson = (f) => JSON.parse(readFileSync(f, 'utf8'));
// Mảng chuỗi / số gọn một dòng cho dễ đọc diff
const writeJson = (f, o) => writeFileSync(f, JSON.stringify(o, null, 2)
  .replace(/\[\s*((?:"[^"\n]*"|-?[\d.]+)(?:,\s*(?:"[^"\n]*"|-?[\d.]+))*)\s*\]/g, (_, m) => `[${m.replace(/,\s*/g, ', ')}]`) + '\n');

// Tên biểu cảm đặt theo 4 ô hàng dưới của từng sheet (expr_1…expr_4)
const EXPRESSIONS = {
  'may-in-01': ['tired', 'sly', 'shocked', 'angry'],
  'ghe-xoay': ['tired', 'sly', 'shocked', 'angry'],
  'sep-hung': ['stern', 'puzzled', 'shocked', 'angry'],
  'minh-nhan-vien': ['tired', 'sheepish', 'panic', 'laughing'],
};
const VIEWS = ['front', 'three_quarter', 'side', 'back'];

for (const name of readdirSync(data('characters')).filter((n) => n.endsWith('.json'))) {
  const file = data('characters', name);
  const c = readJson(file);
  if (c.schemaVersion >= 2) continue;
  const names = EXPRESSIONS[c.id];
  if (!names) throw new Error(`Chưa có tên biểu cảm cho ${c.id}`);
  const key = (part) => `media://images/characters/${c.id}/${c.id}_${part}_v1.png`;
  const dir = join(root, 'media', 'images', 'characters', c.id);
  names.forEach((n, i) => {
    for (const [from, to] of [[`${c.id}_expr_${i + 1}.png`, `${c.id}_${n}_v1.png`]]) {
      if (existsSync(join(dir, from))) renameSync(join(dir, from), join(dir, to));
    }
  });
  for (const v of VIEWS) {
    const from = join(dir, `${c.id}_${v}.png`);
    if (existsSync(from)) renameSync(from, join(dir, `${c.id}_${v}_v1.png`));
  }
  c.schemaVersion = 2;
  c.prompt = c.prompt.replace('stylized 3D cartoon', 'stylized detailed cartoon');
  c.media = {
    sheet: c.media.sheet,
    views: Object.fromEntries(VIEWS.map((v) => [v, key(v)])),
    expressions: Object.fromEntries(names.map((n) => [n, key(n)])),
  };
  writeJson(file, c);
  console.log(`✓ ${c.id}`);
}

const locDir = data('locations');
for (const name of readdirSync(locDir).filter((n) => n.endsWith('.json'))) {
  const file = join(locDir, name);
  const l = readJson(file);
  if (l.schemaVersion >= 2) continue;
  l.schemaVersion = 2;
  delete l.model;
  l.backgrounds = {}; // timeSlot → media://… ; sinh ở GĐ 2
  l.usedAssets = (l.usedAssets ?? []).filter((id) => id !== 'kenney-furniture-kit');
  writeJson(file, l);
  console.log(`✓ ${l.id}`);
}

const assetFile = data('assets', 'kenney-furniture-kit.json');
if (existsSync(assetFile)) { unlinkSync(assetFile); console.log('✓ xoá asset 3D kenney-furniture-kit'); }

// world.json sửa bằng chuỗi để giữ nguyên định dạng các dòng timeSlots
const worldFile = data('world.json');
let w = readFileSync(worldFile, 'utf8');
if (w.includes('"schemaVersion": 1')) {
  w = w.replace('"schemaVersion": 1', '"schemaVersion": 2').replace('Hoạt hình 3D', 'Hoạt hình chi tiết');
  w = w.replace(/,\n  "map": \{[^}]*\}/, ''); // bản đồ 2D chốt ở GĐ 2 / 4
  writeFileSync(worldFile, w);
  console.log('✓ world');
}

// Các loại còn lại chỉ tăng version
for (const dir of ['scenarios', 'videos', 'assets']) {
  for (const name of readdirSync(data(dir)).filter((n) => n.endsWith('.json'))) {
    const f = data(dir, name);
    const o = readJson(f);
    if (o.schemaVersion < 2) { o.schemaVersion = 2; writeJson(f, o); }
  }
}
