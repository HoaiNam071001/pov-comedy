#!/usr/bin/env python3
"""Dựng animatic (bản thô, chưa lồng tiếng) từ file shot JSON.

Dùng: python3 tools/video/animatic.py stories/<tinh-huong>/animatic/<pov>.json [--fps 15]
Ra: media/videos/animatic/<id>_animatic_v<n>.mp4 (local, không commit).

Vì sao tự dựng: cổng 2 chỉ cần kiểm nhịp / bố cục / phụ đề; bản tinh làm ở CapCut.
Mọi trạng thái khung hình là hàm thuần của t (đúng quy tắc thời gian là nguồn duy nhất).
Toạ độ chuẩn hoá theo ảnh phông: x, y ∈ [0,1]; sprite neo ở giữa-đáy, h = tỉ lệ chiều cao phông.
"""
import json, math, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
W, H = 540, 960  # dọc 9:16 cho Shorts / Reels
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
SPEAKER_COLOR = {"may-in-01": "#F2B24D", "sep-hung": "#8EA8FF", "minh-nhan-vien": "#5FD3C4"}


def media(key: str) -> Path:
    return ROOT / "media" / key.removeprefix("media://")


def lerp(a, b, u):
    return a + (b - a) * u


def ease(u):
    return u * u * (3 - 2 * u)


def load_bg(spec):
    loc = json.loads((ROOT / "data/locations" / f"{spec['location']}.json").read_text())
    return Image.open(media(loc["backgrounds"][spec["timeSlot"]])).convert("RGB")


_cache: dict = {}


def sprite(char, pose):
    k = (char, pose)
    if k not in _cache:
        p = ROOT / f"media/images/characters/{char}/{char}_{pose}_v1.png"
        _cache[k] = Image.open(p).convert("RGBA")
    return _cache[k]


def wrap(draw, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def render_frame(bg, shot, u, t):
    """u ∈ [0,1] tiến độ trong shot."""
    bw, bh = bg.size
    (c0, c1) = shot["cam"]
    k = ease(u)
    cx, cy, z = (lerp(c0[i], c1[i], k) for i in range(3))
    vh = bh / z
    vw = vh * W / H
    x0 = min(max(cx * bw - vw / 2, 0), bw - vw)
    y0 = min(max(cy * bh - vh / 2, 0), bh - vh)
    s = H / vh  # pixel màn hình trên pixel phông
    frame = bg.resize((round(bw * s), round(bh * s)), Image.BILINEAR)
    ox, oy = -x0 * s, -y0 * s
    if shot.get("dim"):  # làm tối / mờ nền
        frame = Image.blend(frame, Image.new("RGB", frame.size, "#202030"), shot["dim"])
    canvas = Image.new("RGB", (W, H))
    canvas.paste(frame, (round(ox), round(oy)))
    shake = shot.get("shake", 0) * math.sin(t * 60)
    for sp in shot["sprites"]:
        if not (sp.get("from", 0) <= u <= sp.get("to", 1)):
            continue
        a = sp.get("move", [sp["x"], sp["y"]])
        px = lerp(sp["x"], a[0], k)
        py = lerp(sp["y"], a[1], k)
        im = sprite(sp["char"], sp["pose"])
        hh = sp["h"] * bh * s
        im = im.resize((max(1, round(im.width * hh / im.height)), round(hh)), Image.LANCZOS)
        if sp.get("flip"):
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        sx = px * bw * s + ox - im.width / 2 + (shake if sp.get("shake") else 0)
        sy = py * bh * s + oy - im.height
        canvas.paste(im, (round(sx), round(sy)), im)
    return canvas


def overlay(canvas, spec, shot, idx, total):
    d = ImageDraw.Draw(canvas, "RGBA")
    col = SPEAKER_COLOR.get(spec["pov"], "#60A5FA")
    d.rectangle([3, 3, W - 4, H - 4], outline=col, width=6)  # khung viền POV
    f = ImageFont.truetype(FONT, 26)
    fs = ImageFont.truetype(FONT, 18)
    lines = wrap(d, shot["caption"], f, W - 64)
    bh = len(lines) * 34 + 24
    d.rounded_rectangle([20, H - bh - 70, W - 20, H - 70], 14, fill=(10, 12, 18, 215))
    for i, ln in enumerate(lines):
        d.text((34, H - bh - 58 + i * 34), ln, font=f, fill="white")
    d.rectangle([6, 6, W - 7, 52], fill=(10, 12, 18, 200))
    d.text((22, 20), f"POV {spec['povName']}  ·  shot {idx}/{total}  ·  ANIMATIC", font=fs, fill=col)
    d.text((22, H - 40), shot.get("note", ""), font=fs, fill=(255, 255, 255, 170))


def main():
    spec_path = Path(sys.argv[1])
    fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 15
    spec = json.loads(spec_path.read_text())
    spec["pov"] = spec["id"].split("_pov-")[1]
    bg = load_bg(spec)
    out = ROOT / "media/videos/animatic" / f"{spec['id']}_animatic_v1.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    total = len(spec["shots"])
    with tempfile.TemporaryDirectory() as tmp:
        n = 0
        for i, shot in enumerate(spec["shots"], 1):
            frames = max(1, round((shot["end"] - shot["start"]) * fps))
            for f in range(frames):
                u = f / max(1, frames - 1)
                t = shot["start"] + f / fps
                img = render_frame(bg, shot, u, t)
                overlay(img, spec, shot, i, total)
                img.save(f"{tmp}/f{n:05d}.png")
                n += 1
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{tmp}/f%05d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out)], check=True)
    print(f"✓ {out.relative_to(ROOT)} ({n} khung, {n / fps:.1f}s)")


if __name__ == "__main__":
    main()
