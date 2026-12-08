#!/usr/bin/env node
// Kiểm repo trước commit / trong CI (không cần thư viện ngoài):
//  1. Link tương đối trong *.md trỏ tới file có thật.
//  2. File code quá dài (> 300 dòng) → cảnh báo; prototype và data bỏ qua.
//  3. File nặng (> 5 MB) hoặc media/ lỡ được Git theo dõi → lỗi.
//  4. Quy tắc import giữa các vùng (docs/08-cau-truc-thu-muc.md) → lỗi.
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, dirname, relative, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execSync } from 'node:child_process';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const errors = [];
const warnings = [];
const rel = (p) => relative(root, p).split(sep).join('/');

function tracked() {
  try { return execSync('git ls-files', { cwd: root, encoding: 'utf8' }).split('\n').filter(Boolean); }
  catch { return walk(root).map(rel); }
}
function walk(dir) {
  const out = [];
  for (const n of readdirSync(dir)) {
    if (['.git', 'node_modules', 'media', 'dist', '.next'].includes(n)) continue;
    const p = join(dir, n);
    if (statSync(p).isDirectory()) out.push(...walk(p)); else out.push(p);
  }
  return out;
}
const files = tracked();

// 1. Link trong Markdown
for (const f of files.filter((x) => x.endsWith('.md'))) {
  const text = readFileSync(join(root, f), 'utf8').replace(/```[\s\S]*?```/g, '');
  for (const m of text.matchAll(/\]\(([^)\s]+)\)/g)) {
    const target = m[1].split('#')[0];
    if (!target || /^[a-z]+:/i.test(target)) continue;
    if (!existsSync(resolve(root, dirname(f), target))) errors.push(`${f}: link hỏng → ${m[1]}`);
  }
}

// 2. File quá dài
const CODE = /\.(m?[jt]sx?|py|sh)$/;
for (const f of files.filter((x) => CODE.test(x) && !x.startsWith('docs/prototype/'))) {
  const n = readFileSync(join(root, f), 'utf8').split('\n').length;
  if (n > 300) warnings.push(`${f}: ${n} dòng (> 300) – tách trước khi thêm tính năng`);
}

// 3. File nặng / media
for (const f of files) {
  if (f.startsWith('media/') && f !== 'media/README.md') errors.push(`${f}: media/ không được commit`);
  const p = join(root, f);
  if (existsSync(p) && statSync(p).size > 5 * 1024 * 1024) errors.push(`${f}: file > 5 MB không được commit`);
  if (/(^|\/)\.env(\.|$)/.test(f)) errors.push(`${f}: file .env không được commit`);
}

// 4. Quy tắc import giữa các vùng
const RULES = [
  { from: /^packages\/schema\//, deny: [/@pov\/(core|world3d|ui|i18n)/, /^react/, /^three/], why: 'schema không phụ thuộc package khác, React, three' },
  { from: /^packages\/core\//, deny: [/@pov\/(world3d|ui)/, /^react/, /^three/, /^@react-three/, /zustand/], why: 'core là logic thuần' },
  { from: /^packages\/world3d\//, deny: [/@pov\/ui/, /apps\//], why: 'world3d không dùng ui / app' },
  { from: /^packages\/ui\//, deny: [/^three/, /^@react-three/, /@pov\/(core|world3d)/], why: 'ui không dùng 3D / logic' },
  { from: /^apps\/([^/]+)\//, deny: [/apps\//], why: 'app không import app khác' }
];
const SRC = /\.(m?[jt]sx?)$/;
for (const f of files.filter((x) => SRC.test(x) && /^(apps|packages)\//.test(x) && !/\.test\./.test(x))) {
  const text = readFileSync(join(root, f), 'utf8');
  const imports = [...text.matchAll(/(?:import|export)[^'"]*from\s*['"]([^'"]+)['"]|import\(\s*['"]([^'"]+)['"]\s*\)/g)].map((m) => m[1] || m[2]);
  for (const r of RULES) {
    if (!r.from.test(f)) continue;
    for (const imp of imports) if (r.deny.some((d) => d.test(imp))) errors.push(`${f}: import "${imp}" sai vùng (${r.why})`);
  }
  // Module chỉ được dùng qua index.ts của module khác
  const mod = f.match(/^apps\/[^/]+\/src\/modules\/([^/]+)\//);
  for (const imp of imports) {
    const deep = imp.match(/modules\/([^/]+)\/(.+)/);
    if (deep && (!mod || deep[1] !== mod[1]) && deep[2] !== 'index' && deep[2] !== 'index.ts') {
      errors.push(`${f}: import "${imp}" vào bên trong module ${deep[1]} – chỉ dùng qua modules/${deep[1]}/index.ts`);
    }
  }
  if (/['"][^'"]*\/data\/[^'"]+\.json['"]/.test(text) && !f.startsWith('packages/schema/')) {
    errors.push(`${f}: đọc thẳng data/*.json – dùng loadData() của @pov/schema`);
  }
}

warnings.forEach((w) => console.log(`⚠  ${w}`));
errors.forEach((e) => console.log(`✗  ${e}`));
console.log(`Đã kiểm ${files.length} file.`);
if (errors.length) { console.log(`\n${errors.length} lỗi.`); process.exit(1); }
console.log('✓ Repo sạch.');
