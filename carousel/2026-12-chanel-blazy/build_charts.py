"""White, transparent-background charts for the Chanel x Blazy carousel (Dec 2026).
Usage: python3 build_charts.py <out_dir>
Revenue: Chanel annual results ($bn). Growth: Chanel annual results (2024, 2025) and
Bloomberg's report of H1 2026 (unnamed source, unconfirmed by Chanel). Searches: Carmen's
Google Trends export in ../../chanel-blazy-search-animation/chanel-google-trends-5y.csv."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
SERIF = f"{REPO}/reference-articles/DMSerifDisplay-Regular.ttf"
SANS = f"{REPO}/carousel/creative-director-exits/fonts/Questrial.ttf"
S = 2; W = (255, 255, 255, 255); SOFT = (255, 255, 255, 170)
F = lambda p, s: ImageFont.truetype(p, s * S)

def canvas(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def save(im, name, w, h): im.resize((w, h), Image.LANCZOS).save(f"{OUT}/{name}")

def bars(name, items, unit, fmt, zero_split=False, w=1080, h=760):
    im, d = canvas(w, h)
    d.text((60 * S, 30 * S), unit, font=F(SANS, 34), fill=SOFT, anchor="la")
    vals = [v for _, v, _ in items]
    lo, hi = min(0, min(vals)), max(vals)
    top, base_y = 170, h - 110
    span = hi - lo if zero_split else hi
    zero = base_y - (base_y - top) * ((0 - lo) / span if zero_split else 0)
    n = len(items); bw = 170; gap = (w - 120 - n * bw) / (n - 1)
    for k, (lab, v, note) in enumerate(items):
        x0 = 60 + k * (bw + gap); x1 = x0 + bw
        y = zero - (base_y - top) * (v / span) if zero_split else base_y - (base_y - top) * (v / hi)
        ya, yb = sorted([y, zero])
        d.rectangle([x0 * S, ya * S, x1 * S, yb * S], fill=W)
        if v >= 0:
            d.text(((x0 + x1) / 2 * S, (ya - 18) * S), fmt(v), font=F(SERIF, 64), fill=W, anchor="md")
        else:  # negative value sits inside its bar, in dark ink, so it never meets the year label
            d.text(((x0 + x1) / 2 * S, (ya + yb) / 2 * S), fmt(v), font=F(SERIF, 64), fill=(34, 34, 34, 255), anchor="mm")
        d.text(((x0 + x1) / 2 * S, (base_y + 30) * S), lab, font=F(SANS, 38), fill=W, anchor="ma")
        if note: d.text(((x0 + x1) / 2 * S, (base_y + 76) * S), note, font=F(SANS, 26), fill=SOFT, anchor="ma")
    d.line([60 * S, zero * S, (w - 60) * S, zero * S], fill=SOFT, width=2 * S)
    save(im, name, w, h)

# Slide 2: revenue
bars("slide2-revenue.png",
     [("2021", 15.6, ""), ("2022", 17.2, ""), ("2023", 19.7, ""), ("2024", 18.7, "")],
     "Chanel revenue, in $ billions", lambda v: f"${v}bn")

# Slide 4: growth
bars("slide4-growth.png",
     [("2024", -4, ""), ("2025", 2, ""), ("H1 2026", 16, "reported")],
     "Chanel sales growth, % vs the year before", lambda v: f"{v:+d}%", zero_split=True)

# Slide 1: two stats + search line
rows = [r for r in csv.reader(open(f"{REPO}/chanel-blazy-search-animation/chanel-google-trends-5y.csv")) if r and r[0][:2] == "20" and r[0][:7] >= "2022-01"]
dates = [r[0][:7] for r in rows]; vals = [int(r[1]) for r in rows]
ANN = dates.index("2024-12"); base = sum(vals[ANN - 12:ANN]) / 12
search = round((sum(vals[-12:]) / 12 / base - 1) * 100)
w, h = 1080, 900
im, d = canvas(w, h)
for k, (big, l1, l2) in enumerate([("+16%", "sales, first half 2026", "(reported)"),
                                   (f"+{search}%", "Google searches, last 12 months", "vs the year before Blazy")]):
    x = (60 + k * 510) * S
    d.text((x, 20 * S), big, font=F(SERIF, 170), fill=W, anchor="la")
    d.text((x, 230 * S), l1, font=F(SANS, 32), fill=W, anchor="la")
    d.text((x, 272 * S), l2, font=F(SANS, 32), fill=SOFT, anchor="la")
L, R, T, B = 60, 1020, 400, 800; lo, hi = 40, 100
P = lambda i, v: ((L + (R - L) * i / (len(vals) - 1)) * S, (B - (B - T) * (v - lo) / (hi - lo)) * S)
d.line([P(i, v) for i, v in enumerate(vals)], fill=W, width=7 * S, joint="curve")
x = P(ANN, 0)[0]
for yy in range(T * S, B * S, 28 * S): d.line([x, yy, x, yy + 14 * S], fill=SOFT, width=2 * S)
d.text((x + 12 * S, (B - 10) * S), "Blazy joins Chanel", font=F(SANS, 28), fill=W, anchor="ld")
d.text((L * S, (B + 40) * S), "Google searches for Chanel, worldwide, 0 to 100 scale, 2022 to 2026", font=F(SANS, 26), fill=SOFT, anchor="la")
save(im, "slide1-stats-search.png", w, h)
print("search +", search)
