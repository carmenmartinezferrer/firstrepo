"""White, transparent-background charts for the Chanel x Blazy carousel (Dec 2026).
Usage: python3 build_charts.py <out_dir>
Font: URW Gothic (Century Gothic stand-in; apt-get install -y fonts-urw-base35).
Revenue: Chanel annual results ($bn). Growth: Chanel annual results (2024, 2025) and
Bloomberg's report of H1 2026 (unnamed source, unconfirmed by Chanel). Searches: Carmen's
Google Trends export in ../../chanel-blazy-search-animation/chanel-google-trends-5y.csv."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
BOLD = "/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf"
BOOK = "/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf"
S = 2; W = (255, 255, 255, 255); SOFT = (255, 255, 255, 175); INK = (34, 34, 34, 255)
F = lambda p, s: ImageFont.truetype(p, s * S)

def canvas(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def save(im, name, w, h): im.resize((w, h), Image.LANCZOS).save(f"{OUT}/{name}")

def bars(d, items, x0, x1, top, base_y, fmt, bw, vsize=56, lsize=32, notes=True):
    """Bars between x0 and x1; zero line drawn; negative values sit inside their bar in dark ink."""
    vals = [v for _, v, _ in items]; lo, hi = min(0, min(vals)), max(vals); span = hi - lo
    zero = base_y - (base_y - top) * (-lo / span)
    n = len(items); gap = (x1 - x0 - n * bw) / (n - 1) if n > 1 else 0
    for k, (lab, v, note) in enumerate(items):
        a = x0 + k * (bw + gap); b = a + bw
        y = zero - (base_y - top) * (v / span); ya, yb = sorted([y, zero])
        d.rectangle([a * S, ya * S, b * S, yb * S], fill=W)
        if v >= 0: d.text(((a + b) / 2 * S, (ya - 16) * S), fmt(v), font=F(BOLD, vsize), fill=W, anchor="md")
        else: d.text(((a + b) / 2 * S, (ya + yb) / 2 * S), fmt(v), font=F(BOLD, vsize), fill=INK, anchor="mm")
        d.text(((a + b) / 2 * S, (base_y + 26) * S), lab, font=F(BOOK, lsize), fill=W, anchor="ma")
        if note: d.text(((a + b) / 2 * S, (base_y + 26 + lsize + 10) * S), note, font=F(BOOK, 24), fill=SOFT, anchor="ma")
    d.line([x0 * S, zero * S, x1 * S, zero * S], fill=SOFT, width=2 * S)

PINK = (214, 68, 122, 255)
def bar_chart(name, items, unit, fmt, note=None):
    w, h = 1080, 760; im, d = canvas(w, h)
    d.text((60 * S, 20 * S), unit, font=F(BOLD, 48), fill=W, anchor="la")
    top0 = 240 if note else 170
    bars(d, items, 60, w - 60, top0, h - 120, fmt, 170, vsize=60, lsize=38)
    if note:  # change label above one bar: (bar index, big text, small line)
        k, big, small = note; n = len(items); gap = (w - 120 - n * 170) / (n - 1)
        cx = 60 + k * (170 + gap) + 85
        hi = max(v for _, v, _ in items); top = h - 120 - (h - 120 - top0) * items[k][1] / hi
        d.text((cx * S, (top - 84) * S), big, font=F(BOLD, 56), fill=PINK, anchor="md")
        d.text((cx * S, (top - 146) * S), small, font=F(BOOK, 24), fill=W, anchor="md")
    save(im, name, w, h)

bar_chart("slide2-revenue.png",
          [("2021", 15.6, ""), ("2022", 17.2, ""), ("2023", 19.7, ""), ("2024", 18.7, "")],
          "Chanel revenue, in $ billions", lambda v: f"${v}bn", note=(3, "-4%", "like for like"))
bar_chart("slide4-growth.png",
          [("2024", -4, ""), ("2025", 2, ""), ("H1 2026", 16, "reported")],
          "Chanel sales growth, % vs the year before", lambda v: f"{v:+d}%")

# Slide 1: sales bars and search bars side by side
rows = [r for r in csv.reader(open(f"{REPO}/chanel-blazy-search-animation/chanel-google-trends-5y.csv")) if r and r[0][:2] == "20"]
dates = [r[0][:7] for r in rows]; vals = [int(r[1]) for r in rows]
ANN = dates.index("2024-12")
before = sum(vals[ANN - 12:ANN]) / 12; after = sum(vals[-12:]) / 12
search = round((after / before - 1) * 100)
w, h = 1080, 900; im, d = canvas(w, h)
panels = [
    ("Sales", "+16%", "% vs the year before", [("2024", -4, ""), ("H1 2026", 16, "reported")], lambda v: f"{v:+d}%"),
    ("Google searches", f"+{search}%", "average monthly searches, 0 to 100", [("year before\nBlazy", round(before), ""), ("last 12\nmonths", round(after), "")], lambda v: f"{v}"),
]
for k, (title, big, unit, items, fmt) in enumerate(panels):
    x0 = 60 + k * 520; x1 = x0 + 440
    d.text((x0 * S, 10 * S), big, font=F(BOLD, 120), fill=W, anchor="la")
    d.text((x0 * S, 160 * S), title, font=F(BOLD, 36), fill=W, anchor="la")
    d.text((x0 * S, 206 * S), unit, font=F(BOOK, 26), fill=SOFT, anchor="la")
    if k == 1:  # searches: bars from zero
        top, base_y, bw = 330, 760, 150
        hi = max(v for _, v, _ in items)
        gap = (x1 - x0 - 2 * bw)
        for j, (lab, v, _) in enumerate(items):
            a = x0 + j * (bw + gap); b = a + bw; y = base_y - (base_y - top) * v / hi
            d.rectangle([a * S, y * S, b * S, base_y * S], fill=W)
            d.text(((a + b) / 2 * S, (y - 16) * S), fmt(v), font=F(BOLD, 56), fill=W, anchor="md")
            d.multiline_text(((a + b) / 2 * S, (base_y + 26) * S), lab, font=F(BOOK, 30), fill=W, anchor="ma", align="center", spacing=4 * S)
        d.line([x0 * S, base_y * S, x1 * S, base_y * S], fill=SOFT, width=2 * S)
    else:
        bars(d, items, x0, x1, 330, 760, fmt, 150, vsize=56, lsize=30)
save(im, "slide1-stats-search.png", w, h)
print("search +", search, round(before), round(after))
