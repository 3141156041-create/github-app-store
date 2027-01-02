#!/usr/bin/env python3
"""Generate NSIS MUI welcome/header bitmaps from assets/icon.png.

CI runs this before makensis so no binary bitmap has to be committed.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\msyh.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default="0.10.11")
    parser.add_argument("--welcome", default=str(ROOT / "installer" / "welcome.bmp"))
    parser.add_argument("--header", default=str(ROOT / "installer" / "header.bmp"))
    args = parser.parse_args()

    icon = Image.open(ROOT / "assets" / "icon.png").convert("RGBA")

    welcome = Image.new("RGB", (164, 314), (241, 245, 249))
    draw = ImageDraw.Draw(welcome)
    mark = icon.resize((96, 96), Image.LANCZOS)
    welcome.paste(mark, (34, 52), mark)
    draw.text((82, 168), "GitHub", font=font(22), fill=(15, 23, 42),
              anchor="ma")
    draw.text((82, 198), "软件商店", font=font(22), fill=(15, 23, 42),
              anchor="ma")
    draw.rounded_rectangle((47, 240, 117, 266), 13, fill=(219, 234, 254))
    draw.text((82, 245), f"v{args.version}", font=font(13),
              fill=(37, 99, 235), anchor="ma")
    Path(args.welcome).parent.mkdir(parents=True, exist_ok=True)
    welcome.save(args.welcome)

    header = Image.new("RGB", (150, 57), (255, 255, 255))
    draw = ImageDraw.Draw(header)
    mark = icon.resize((42, 42), Image.LANCZOS)
    header.paste(mark, (8, 7), mark)
    draw.text((58, 10), "GitHub", font=font(15), fill=(15, 23, 42))
    draw.text((58, 31), "软件商店", font=font(15), fill=(37, 99, 235))
    Path(args.header).parent.mkdir(parents=True, exist_ok=True)
    header.save(args.header)
    print("wrote", args.welcome, args.header)


if __name__ == "__main__":
    main()
