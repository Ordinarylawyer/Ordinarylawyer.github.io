# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""トップページの OGP 画像（og-image.png, 1280×640）を作る。

使い方（リポジトリのルートで）:
    uv run tools/make_og_image.py [日本語フォントのパス]

アイコンは icons/ のものを使う。アプリを足したら APPS に加えて作り直す。
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
APPS = ["calc64", "sohikaku", "houjin-daihyosha", "saiken-haitou", "kenu-haitou", "judge388"]
W, H = 1280, 640
BG, FG, MUTED, RULE = "#fbfaf8", "#1c1a17", "#6b6560", "#e2ddd6"

FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
]


def font(size: int) -> ImageFont.FreeTypeFont:
    paths = sys.argv[1:] + FONT_CANDIDATES
    for p in paths:
        if Path(p).exists():
            # Noto Sans CJK の .ttc は index 0 が JP
            return ImageFont.truetype(p, size, index=0)
    raise SystemExit("日本語フォントが見つかりません。パスを引数で渡してください。")


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

title = "民事実務の Web アプリ"
sub = "ブラウザで開いて、計算・判定・書面作成"
ft, fs = font(76), font(36)
d.text((W / 2, 150), title, font=ft, fill=FG, anchor="mm")
d.text((W / 2, 240), sub, font=fs, fill=MUTED, anchor="mm")
d.line((W / 2 - 300, 300, W / 2 + 300, 300), fill=RULE, width=3)

size, gap = 150, 36
total = len(APPS) * size + (len(APPS) - 1) * gap
x = (W - total) // 2
for name in APPS:
    icon = Image.open(ROOT / "icons" / f"{name}.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=32, fill=255)
    alpha = Image.composite(icon.getchannel("A"), mask, mask)
    icon.putalpha(alpha)
    img.paste(icon, (x, 360), icon)
    x += size + gap

d.text((W / 2, 585), "ordinarylawyer.github.io", font=font(30), fill=MUTED, anchor="mm")
img.save(ROOT / "og-image.png", optimize=True)
print("og-image.png を作りました")
