// Dịch khoá media logic (media://...) sang đường dẫn/URL thật theo config/storage.json.
// Đổi backend (local -> r2) chỉ cần sửa "active" trong config, không phải sửa dữ liệu.
import { readFileSync } from 'node:fs';
import { resolve, join } from 'node:path';

const PREFIX = 'media://';

export function loadStorageConfig(rootDir) {
  return JSON.parse(readFileSync(join(rootDir, 'config', 'storage.json'), 'utf8'));
}

export function isMediaKey(value) {
  return typeof value === 'string' && value.startsWith(PREFIX);
}

export function resolveMedia(key, config, rootDir = '.', backend = config.active) {
  if (!isMediaKey(key)) throw new Error(`Không phải khoá media: ${key}`);
  const path = key.slice(PREFIX.length);
  const b = config.backends[backend];
  if (!b) throw new Error(`Backend không tồn tại: ${backend}`);
  if (backend === 'local') return resolve(rootDir, b.root, path);
  return `${b.baseUrl.replace(/\/$/, '')}/${path}`;
}
