"""Slide 2 stat bubbles, white outline circles on transparent background, URW Gothic (Century Gothic stand-in).
Equal-size circles on purpose: the four numbers are different measures, so size must not imply scale.
Usage: python3 build_bubbles.py <out_dir>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BOLD = "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
BOOK = "/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf"
S = 2; W, H = 1080, 760; WHITE = (255, 255, 255, 255); SOFT = (255, 255, 255, 190)
F = lambda p, s: ImageFont.truetype(p, s * S)
im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
R = 165
bubbles = [  # centre x, centre y, big, small lines
    (290, 185, "+16%", 96, ["sales, first half", "of 2026 (reported)"]),
    (770, 205, "+13%", 96, ["Google searches vs", "the year before Blazy"]),
    (320, 570, "#1", 96, ["on the Lyst Index,", "Q1 and Q2 2026"]),
    (780, 580, "Designer\nof the Year", 44, ["The Fashion", "Awards 2026"]),
]
for cx, cy, big, bs, lines in bubbles:
    d.ellipse([(cx - R) * S, (cy - R) * S, (cx + R) * S, (cy + R) * S], outline=WHITE, width=4 * S)
    if "\n" in big:
        d.multiline_text((cx * S, (cy - 4) * S), big, font=F(BOLD, bs), fill=WHITE, anchor="md", align="center", spacing=6 * S)
    else:
        d.text((cx * S, (cy - 4) * S), big, font=F(BOLD, bs), fill=WHITE, anchor="md")
    for k, line in enumerate(lines):
        d.text((cx * S, (cy + 24 + k * 34) * S), line, font=F(BOOK, 26), fill=SOFT, anchor="ma")
im.resize((W, H), Image.LANCZOS).save(f"{OUT}/slide1-bubbles.png")
