"""DFB section divider ("breaker"): two thin offset pink lines with dots, like it's critical.'s orange one.

Usage: python3 make_divider.py OUT.png [--variant 1|2|3]
Transparent PNG, 1456 x 164, DFB pink #D6447A. Used for every [BREAKER] in a post pack.
"""
import sys
from PIL import Image, ImageDraw

PINK = (214, 68, 122, 255)
S = 4  # supersample for smooth edges
W, H = 1456, 164
VARIANTS = {
    "1": {"lines": [(130, 736, 72), (522, 1166, 96)], "dots": [(450, 52), (270, 104), (1033, 95)]},
    "2": {"lines": [(290, 930, 70), (110, 760, 98)], "dots": [(600, 50), (880, 70), (330, 118)]},
    "3": {"lines": [(200, 820, 84), (640, 1300, 84)], "dots": [(420, 64), (980, 104), (1240, 84)]},
}

def main():
    out = sys.argv[1]
    v = VARIANTS[sys.argv[sys.argv.index("--variant") + 1] if "--variant" in sys.argv else "1"]
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x0, x1, y in v["lines"]:
        d.line([(x0 * S, y * S), (x1 * S, y * S)], fill=PINK, width=3 * S)
    for x, y in v["dots"]:
        r = 9 * S; d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=PINK)
    im.resize((W, H), Image.LANCZOS).save(out); print(out)

if __name__ == "__main__":
    main()
