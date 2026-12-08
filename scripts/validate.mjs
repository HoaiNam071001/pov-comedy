#!/usr/bin/env node
// Kiểm tra dữ liệu trong data/: JSON hợp lệ, id, trường bắt buộc, tham chiếu, file media.
// Chạy: node scripts/validate.mjs   (không cần cài thư viện)
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadStorageConfig, isMediaKey, resolveMedia } from './lib/media.mjs';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const dataDir = join(root, 'data');
const schema = JSON.parse(readFileSync(join(root, 'schemas', 'schema.json'), 'utf8'));
const storage = loadStorageConfig(root);

const errors = [];
const warnings = [];
const ID_RE = /^[a-z0-9]+(?:[-_][a-z0-9]+)*$/;
const db = {}; // type -> Map(id -> {file, data})

function readJson(file) {
  try { return JSON.parse(readFileSync(file, 'utf8')); }
  catch (e) { errors.push(`${rel(file)}: JSON lỗi – ${e.message}`); return null; }
}
const rel = (f) => f.replace(root + '/', '');

// 1. Đọc tất cả file
const world = readJson(join(dataDir, 'world.json'));
for (const [type, def] of Object.entries(schema.types)) {
  db[type] = new Map();
  const dir = join(dataDir, def.dir);
  if (!existsSync(dir)) continue;
  for (const name of readdirSync(dir).filter((n) => n.endsWith('.json'))) {
    const file = join(dir, name);
    const data = readJson(file);
    if (!data) continue;
    const expected = basename(name, '.json');
    if (data.id !== expected) errors.push(`${rel(file)}: id "${data.id}" phải trùng tên file "${expected}"`);
    if (!ID_RE.test(data.id ?? '')) errors.push(`${rel(file)}: id "${data.id}" chỉ được dùng a-z, 0-9, - và _`);
    if (db[type].has(data.id)) errors.push(`${rel(file)}: id trùng "${data.id}"`);
    db[type].set(data.id, { file, data });
  }
}

// Lấy giá trị theo đường dẫn kiểu "timeline[].who"
function getValues(obj, path) {
  let current = [obj];
  for (const part of path.split('.')) {
    const isArr = part.endsWith('[]');
    const key = isArr ? part.slice(0, -2) : part;
    current = current.flatMap((o) => {
      const v = o?.[key];
      if (v === undefined || v === null) return [];
      return isArr ? (Array.isArray(v) ? v : []) : [v];
    });
  }
  return current.flatMap((v) => (Array.isArray(v) ? v : [v]));
}

// Tìm mọi khoá media:// trong một object
function collectMedia(obj, out = []) {
  if (isMediaKey(obj)) out.push(obj);
  else if (Array.isArray(obj)) obj.forEach((v) => collectMedia(v, out));
  else if (obj && typeof obj === 'object') Object.values(obj).forEach((v) => collectMedia(v, out));
  return out;
}

const timeSlots = new Set((world?.timeSlots ?? []).map((t) => t.id));

// 2. Kiểm tra từng bản ghi
const allRecords = [];
for (const [type, def] of Object.entries(schema.types)) {
  for (const { file, data } of db[type].values()) {
    allRecords.push({ file, data });
    for (const field of def.required ?? []) {
      if (getValues(data, field).length === 0) errors.push(`${rel(file)}: thiếu trường bắt buộc "${field}"`);
    }
    if (data.schemaVersion !== undefined && data.schemaVersion !== schema.schemaVersion) {
      errors.push(`${rel(file)}: schemaVersion ${data.schemaVersion} ≠ ${schema.schemaVersion} (chạy script trong scripts/migrate/)`);
    }
    for (const [field, allowed] of Object.entries(def.enums ?? {})) {
      if (data[field] !== undefined && !allowed.includes(data[field])) {
        errors.push(`${rel(file)}: "${field}" = "${data[field]}" không hợp lệ (cho phép: ${allowed.join(', ')})`);
      }
    }
    for (const [path, target] of Object.entries(def.refs ?? {})) {
      for (const id of getValues(data, path)) {
        if (!db[target].has(id)) errors.push(`${rel(file)}: "${path}" tham chiếu ${target} "${id}" không tồn tại`);
      }
    }
    if (type === 'scenario' && data.timeSlot && !timeSlots.has(data.timeSlot)) {
      errors.push(`${rel(file)}: timeSlot "${data.timeSlot}" không có trong world.json`);
    }
    if (type === 'location') {
      for (const slot of Object.keys(data.backgrounds ?? {})) {
        if (!timeSlots.has(slot)) errors.push(`${rel(file)}: backgrounds."${slot}" không phải khung giờ trong world.json`);
      }
    }
    if (type === 'video' && data.scenario && data.pov) {
      const sc = db.scenario.get(data.scenario)?.data;
      if (sc && !sc.characters?.includes(data.pov)) {
        warnings.push(`${rel(file)}: POV "${data.pov}" không nằm trong danh sách nhân vật của tình huống`);
      }
    }
  }
}
if (world && world.schemaVersion !== schema.schemaVersion) errors.push(`data/world.json: schemaVersion ${world.schemaVersion} ≠ ${schema.schemaVersion}`);
if (world) allRecords.push({ file: join(dataDir, 'world.json'), data: world });

// 3. Kiểm tra file media (chỉ khi backend là local)
if (storage.active === 'local') {
  let missing = 0;
  for (const { file, data } of allRecords) {
    for (const key of collectMedia(data)) {
      if (!existsSync(resolveMedia(key, storage, root))) {
        missing++;
        if (process.argv.includes('--media')) warnings.push(`${rel(file)}: chưa có file ${key}`);
      }
    }
  }
  if (missing && !process.argv.includes('--media')) {
    warnings.push(`${missing} file media chưa có trong media/ (chạy với --media để xem chi tiết)`);
  }
}

// 4. Báo cáo
const counts = Object.entries(db).map(([t, m]) => `${m.size} ${t}`).join(', ');
console.log(`Đã đọc: ${counts}`);
warnings.forEach((w) => console.log(`⚠  ${w}`));
errors.forEach((e) => console.log(`✗  ${e}`));
if (errors.length) { console.log(`\n${errors.length} lỗi.`); process.exit(1); }
console.log('✓ Dữ liệu hợp lệ.');
