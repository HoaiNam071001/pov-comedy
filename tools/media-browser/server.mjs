// Trình xem media nội bộ: duyệt thư mục media/, xem ảnh / video / âm thanh, mở .blend / .glb bằng Blender.
// Chạy:  node tools/media-browser/server.mjs   rồi mở http://127.0.0.1:4173
// Chỉ nghe localhost, chỉ đọc trong media/, lệnh mở app cần token trong trang (chống trang web lạ gọi vào).
import { createServer } from 'node:http';
import { createReadStream, realpathSync, existsSync } from 'node:fs';
import { readdir, stat, lstat, readFile } from 'node:fs/promises';
import { execFile, spawn } from 'node:child_process';
import { randomBytes } from 'node:crypto';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const MEDIA = realpathSync(path.resolve(HERE, '../../media'));
const PORT = Number(process.env.PORT) || 4173;
const TOKEN = randomBytes(16).toString('hex');
const BLENDER_BIN = '/Applications/Blender.app/Contents/MacOS/Blender';
const MIME = {
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.gif': 'image/gif',
  '.svg': 'image/svg+xml', '.mp4': 'video/mp4', '.webm': 'video/webm', '.mov': 'video/quicktime',
  '.wav': 'audio/wav', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.m4a': 'audio/mp4', '.json': 'application/json',
  '.txt': 'text/plain; charset=utf-8', '.md': 'text/plain; charset=utf-8',
};
const IMPORT_EXT = new Set(['.glb', '.gltf', '.fbx', '.obj']);

// Đổi đường dẫn tương đối trong media/ thành tuyệt đối; null nếu thoát ra ngoài (kể cả qua symlink)
function safePath(rel) {
  const abs = path.resolve(MEDIA, '.' + path.sep + (rel || ''));
  if (!existsSync(abs)) return null;
  const real = realpathSync(abs);
  return real === MEDIA || real.startsWith(MEDIA + path.sep) ? real : null;
}

function send(res, code, body, type = 'application/json') {
  res.writeHead(code, { 'content-type': type, 'cache-control': 'no-store' });
  res.end(typeof body === 'string' ? body : JSON.stringify(body));
}

// Duyệt đệ quy toàn bộ media/, trả danh sách phẳng (bỏ file ẩn); giới hạn để không treo khi thư mục quá lớn
const MAX_FILES = 5000;
async function walk(dir, rel, out) {
  for (const name of await readdir(dir)) {
    if (name.startsWith('.') || out.length >= MAX_FILES) continue;
    const abs = path.join(dir, name);
    const s = await lstat(abs);
    if (s.isSymbolicLink()) continue; // không đi theo symlink: tránh vòng lặp và thoát ra ngoài media/
    const r = rel ? rel + '/' + name : name;
    if (s.isDirectory()) await walk(abs, r, out);
    else out.push({ path: r, name, folder: rel, size: s.size, mtime: s.mtimeMs });
  }
}
async function listAll() {
  const out = [];
  await walk(MEDIA, '', out);
  return out;
}

// Đọc docs/02-lo-trinh.md (giai đoạn + việc) và docs/tasks/checks.md (việc chờ thử tay) thành JSON cho tab Kế hoạch
const ROOT = path.resolve(HERE, '../..');
function parsePlan(md) {
  const phases = [];
  let cur = null;
  for (const line of md.split('\n')) {
    const h = /^## (GĐ \d+) – (.+?)\s*(✅|▶)?\s*$/.exec(line);
    if (h) { cur = { id: h[1], title: h[2], status: h[3] === '✅' ? 'done' : h[3] === '▶' ? 'active' : 'todo', goal: '', doneWhen: '', tasks: [] }; phases.push(cur); continue; }
    if (/^## /.test(line)) { cur = null; continue; }
    if (!cur) continue;
    const t = /^- \[( |x)\] (.+)$/.exec(line);
    if (t) cur.tasks.push({ done: t[1] === 'x', text: t[2] });
    else if (line.startsWith('Mục tiêu:')) cur.goal = line.slice(9).trim();
    else if (line.startsWith('**Xong khi:**')) cur.doneWhen = line.slice(13).trim();
  }
  return phases;
}
function parseChecks(md) {
  const groups = [];
  let cur = null;
  for (const line of md.split('\n')) {
    const h = /^## (.+)$/.exec(line);
    if (h) { cur = { title: h[1].replace(/\[(.+?)\]\(.+?\)/g, '$1').replace(/·.*$/, '').trim(), tasks: [] }; groups.push(cur); continue; }
    const t = /^- \[( |x)\] (.+)$/.exec(line);
    if (cur && t) cur.tasks.push({ done: t[1] === 'x', text: t[2] });
  }
  return groups.filter((g) => g.tasks.length);
}

function openFile(abs, how) {
  const ext = path.extname(abs).toLowerCase();
  if (how === 'finder') return execFile('open', ['-R', abs]);
  if (ext === '.blend') return execFile('open', ['-a', 'Blender', abs]);
  if (IMPORT_EXT.has(ext)) {
    // Đường dẫn truyền qua biến môi trường, không ghép vào mã Python
    const code = 'import bpy,os;bpy.ops.wm.read_factory_settings(use_empty=True);' +
      'p=os.environ["POV_FILE"];e=p.lower().rsplit(".",1)[-1];' +
      '(bpy.ops.import_scene.gltf(filepath=p) if e in("glb","gltf") else bpy.ops.wm.obj_import(filepath=p) if e=="obj" else bpy.ops.import_scene.fbx(filepath=p))';
    return spawn(BLENDER_BIN, ['--python-expr', code], { detached: true, stdio: 'ignore', env: { ...process.env, POV_FILE: abs } }).unref();
  }
  return execFile('open', [abs]);
}

function serveFile(req, res, abs) {
  const s = realpathSync(abs);
  const type = MIME[path.extname(s).toLowerCase()] || 'application/octet-stream';
  stat(s).then(({ size }) => {
    const m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
    if (m) { // video / âm thanh cần Range để tua
      const start = m[1] ? Number(m[1]) : 0;
      const end = m[2] ? Number(m[2]) : size - 1;
      res.writeHead(206, { 'content-type': type, 'content-range': `bytes ${start}-${end}/${size}`, 'accept-ranges': 'bytes', 'content-length': end - start + 1 });
      return createReadStream(s, { start, end }).pipe(res);
    }
    res.writeHead(200, { 'content-type': type, 'content-length': size, 'accept-ranges': 'bytes' });
    createReadStream(s).pipe(res);
  });
}

const server = createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  if (!['127.0.0.1:' + PORT, 'localhost:' + PORT].includes(req.headers.host)) return send(res, 403, { error: 'host' });
  try {
    if (url.pathname === '/') {
      const html = (await readFile(path.join(HERE, 'index.html'), 'utf8')).replace('__TOKEN__', TOKEN);
      return send(res, 200, html, 'text/html; charset=utf-8');
    }
    if (url.pathname === '/api/files') return send(res, 200, await listAll());
    if (url.pathname === '/api/plan') {
      const [plan, checks] = await Promise.all([
        readFile(path.join(ROOT, 'docs/02-lo-trinh.md'), 'utf8'),
        readFile(path.join(ROOT, 'docs/tasks/checks.md'), 'utf8').catch(() => ''),
      ]);
      return send(res, 200, { phases: parsePlan(plan), checks: parseChecks(checks) });
    }
    if (url.pathname === '/file') {
      const abs = safePath(url.searchParams.get('path') || '');
      return abs ? serveFile(req, res, abs) : send(res, 404, { error: 'Không có file' });
    }
    if (url.pathname === '/api/open' && req.method === 'POST') {
      if (req.headers['x-token'] !== TOKEN) return send(res, 403, { error: 'token' });
      let body = '';
      for await (const c of req) body += c;
      const { path: rel, how } = JSON.parse(body);
      const abs = safePath(rel);
      if (!abs) return send(res, 404, { error: 'Không có file' });
      openFile(abs, how);
      return send(res, 200, { ok: true });
    }
    send(res, 404, { error: 'not found' });
  } catch (e) {
    send(res, 500, { error: String(e.message || e) });
  }
});

server.listen(PORT, '127.0.0.1', () => console.log(`Media browser: http://127.0.0.1:${PORT}  (thư mục: ${MEDIA})`));
