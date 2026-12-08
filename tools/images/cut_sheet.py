"""Tách từng ô của character sheet (lưới 4×2) khỏi nền xám → PNG trong suốt.

Chạy: python tools/images/cut_sheet.py <id> [<id> ...]   (cần: pip install "rembg[cpu]" pillow numpy)
Vào : media/images/characters/<id>_sheet_v1.png
Ra  : media/images/characters/<id>/<id>_<ô>.png  (hàng 1: góc nhìn, hàng 2: expr_1..4)
Sau đó đổi tên expr_N → tên biểu cảm + hậu tố _v1 như `scripts/migrate/002-sang-2d.mjs` (cho nhân vật mới: làm tay + ghi `media.expressions`).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from rembg import new_session, remove

ROOT = Path(__file__).resolve().parents[2] / "media/images/characters"
COLS = ["front", "three_quarter", "side", "back"]
ROW_NAMES = [COLS, ["expr_1", "expr_2", "expr_3", "expr_4"]]
PAD = 8  # lề giữ lại quanh nhân vật


def cut(char_id: str, session) -> None:
    sheet = Image.open(ROOT / f"{char_id}_sheet_v1.png").convert("RGB")
    w, h = sheet.size
    cw, ch = w // 4, h // 2
    out_dir = ROOT / char_id
    out_dir.mkdir(exist_ok=True)
    for r, names in enumerate(ROW_NAMES):
        for c, name in enumerate(names):
            cell = sheet.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
            rgba = remove(cell, session=session, alpha_matting=False)
            alpha = np.array(rgba)[:, :, 3]
            ys, xs = np.where(alpha > 16)
            if len(xs) == 0:
                print(f"  ! {name}: rỗng")
                continue
            box = (max(xs.min() - PAD, 0), max(ys.min() - PAD, 0),
                   min(xs.max() + PAD, cw), min(ys.max() + PAD, ch))
            rgba.crop(box).save(out_dir / f"{char_id}_{name}.png")
            print(f"  {char_id}_{name}.png")


if __name__ == "__main__":
    sess = new_session("isnet-general-use")
    for cid in sys.argv[1:]:
        print(cid)
        cut(cid, sess)
