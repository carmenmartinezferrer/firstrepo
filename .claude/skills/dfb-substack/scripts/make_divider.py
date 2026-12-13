"""DFB section breaker: an original DFB design built from data marks, in DFB pink.

Usage: python3 make_divider.py OUT.png --style dots|bars|dots_bars|sparkline|axis
Transparent PNG, 1456 x 164, DFB pink #D6447A (black #222 accents).
"""
import sys
from PIL import Image, ImageDraw

PINK = (214, 68, 122, 255); INK = (34, 34, 34, 255)
S = 4; W, H = 1456, 164
def P(x, y): return (x * S, y * S)

def sparkline(d):
    pts = [(468, 104), (548, 88), (628, 96), (708, 70), (788, 80), (868, 52), (948, 60)]
    d.line([P(*p) for p in pts], fill=PINK, width=3 * S, joint="curve")
    for i, (x, y) in enumerate(pts):
        r = (8 if i == len(pts) - 1 else 5) * S
        d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=PINK)

def axis(d):
    y = 82
    d.line([P(328, y), P(1128, y)], fill=INK, width=2 * S)
    for x in range(328, 1129, 80):
        d.line([P(x, y - 7), P(x, y + 7)], fill=INK, width=2 * S)
    r = 10 * S; x = 888
    d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=PINK)

def bars(d):
    heights = [18, 30, 24, 44, 36, 58, 40, 26, 14]
    w, gap = 14, 12; total = len(heights) * w + (len(heights) - 1) * gap
    x = (W - total) // 2; base = 112
    for i, h in enumerate(heights):
        d.rectangle([P(x, base - h), P(x + w, base)], fill=PINK if i == 5 else INK)
        x += w + gap
    d.line([P(468, base + 6), P(988, base + 6)], fill=PINK, width=2 * S)

def dots(d):
    y = 82
    d.line([P(368, y), P(1088, y)], fill=PINK, width=3 * S)
    for x, r in [(368, 6), (488, 6), (648, 6), (768, 6), (908, 10), (1088, 6)]:
        d.ellipse([x * S - r * S, y * S - r * S, x * S + r * S, y * S + r * S], fill=PINK)

def dots_bars(d):
    y = 104
    d.line([P(368, y), P(1088, y)], fill=PINK, width=3 * S)
    for x, r in [(368, 6), (1088, 6)]:
        d.ellipse([x * S - r * S, y * S - r * S, x * S + r * S, y * S + r * S], fill=PINK)
    heights = [14, 24, 18, 34, 28, 46, 30, 20, 12]
    w, gap = 12, 12; total = len(heights) * w + (len(heights) - 1) * gap
    x = (W - total) // 2
    for i, h in enumerate(heights):
        d.rectangle([P(x, y - 8 - h), P(x + w, y - 8)], fill=PINK if i == 5 else INK)
        x += w + gap

STYLES = {"sparkline": sparkline, "axis": axis, "bars": bars, "dots": dots, "dots_bars": dots_bars}

def main():
    out = sys.argv[1]; style = sys.argv[sys.argv.index("--style") + 1] if "--style" in sys.argv else "sparkline"
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); STYLES[style](ImageDraw.Draw(im))
    im.resize((W, H), Image.LANCZOS).save(out); print(out)

if __name__ == "__main__":
    main()
