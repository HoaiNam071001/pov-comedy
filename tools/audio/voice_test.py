#!/usr/bin/env python3
"""Sinh giọng đọc thử (Edge TTS) cho từng nhân vật – chỉ để nghe thử GĐ 1.

Chạy:  python3 tools/audio/voice_test.py [id-nhân-vật ...]
Cần:   pip install edge-tts   (không cần API key)
Ra:    media/audio/voices/<id>/<id>_voicetest_<n>_v1.mp3  (không ghi đè; có rồi thì bỏ qua)
"""
import asyncio, json, sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[2]
CONFIG = json.loads((Path(__file__).parent / "voice_test_lines.json").read_text(encoding="utf-8"))


async def save_with_retry(text: str, cfg: dict, out: Path, tries: int = 8) -> None:
    for attempt in range(1, tries + 1):
        try:
            tmp = out.with_suffix(".part")  # ghi tạm rồi đổi tên, tránh để lại file hỏng
            await edge_tts.Communicate(text, cfg["voice"], rate=cfg["rate"], pitch=cfg["pitch"]).save(str(tmp))
            tmp.rename(out)
            return
        except Exception as err:  # dịch vụ không chính thức, lỗi chập chờn là bình thường
            if attempt == tries:
                raise
            print(f"  thử lại ({attempt}/{tries - 1}): {type(err).__name__}")
            await asyncio.sleep(3 * attempt)


async def render(char_id: str, cfg: dict) -> None:
    out_dir = ROOT / "media" / "audio" / "voices" / char_id
    out_dir.mkdir(parents=True, exist_ok=True)
    for i, text in enumerate(cfg["lines"], 1):
        out = out_dir / f"{char_id}_voicetest_{i}_v1.mp3"
        if out.exists():
            continue
        await save_with_retry(text, cfg, out)
        print("ok", out.relative_to(ROOT))
        await asyncio.sleep(1.5)  # gọi dồn dập dễ bị dịch vụ ngắt kết nối


async def main() -> None:
    ids = sys.argv[1:] or list(CONFIG)
    for char_id in ids:
        await render(char_id, CONFIG[char_id])


asyncio.run(main())
