"""Chanel search interest overlay for the Blazy Designer of the Year reel.
White line, transparent background, 10 s, 1080x1080. Usage: python3 build.py <trends.csv> <outdir>"""
import csv, sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SERIF = f"{REPO}/reference-articles/DMSerifDisplay-Regular.ttf"
SANS = f"{REPO}/carousel/creative-director-exits/fonts/Questrial.ttf"

rows = [r for r in csv.reader(open(SRC)) if r and r[0][:2] == "20" and r[0][:7] >= "2022-01"]
dates = [r[0][:7] for r in rows]
vals = [int(r[1].replace("<1", "0")) for r in rows]
ANN = dates.index("2024-12")                      # Blazy announced 12 Dec 2024
base = vals[ANN - 12:ANN]                          # Dec 2023 to Nov 2024
last = vals[-12:]                                  # Dec 2025 to Nov 2026
BASE = sum(base) / 12
HEAD = round((sum(last) / 12 / BASE - 1) * 100)
base_peak = max(base)
PEAKS = [ANN, dates.index("2025-12"), len(vals) - 1]   # Blazy era high points
print(f"baseline avg {BASE:.1f}, last-12 avg {sum(last)/12:.1f}, headline +{HEAD}%")

def pchip(y, sub=16):
    n = len(y); dl = [y[i + 1] - y[i] for i in range(n - 1)]
    m = [dl[0]] + [0 if dl[i - 1] * dl[i] <= 0 else 2 / (1 / dl[i - 1] + 1 / dl[i]) for i in range(1, n - 1)] + [dl[-1]]
    out = []
    for i in range(n - 1):
        for j in range(sub):
            u = j / sub; h00 = 2*u**3 - 3*u**2 + 1; h10 = u**3 - 2*u**2 + u; h01 = -2*u**3 + 3*u**2; h11 = u**3 - u**2
            out.append((i + u, h00 * y[i] + h10 * m[i] + h01 * y[i + 1] + h11 * m[i + 1]))
    return out + [(n - 1, y[-1])]
SMOOTH = pchip(vals)

S = 2; W = H = 1080
L, R, T, B = 60, 1010, 470, 900
lo, hi = 40, 100
def xy(i, v): return (L + (R - L) * i / (len(vals) - 1), B - (B - T) * (v - lo) / (hi - lo))
FPS, DUR, DRAW = 30, 13.0, 9.5
WHITE, DIM = (255, 255, 255, 255), (255, 255, 255, 120)
f = lambda p, s: ImageFont.truetype(p, s * S)
os.makedirs(f"{OUT}/frames", exist_ok=True)

def ease(t): return 1 - (1 - t) ** 3
def dashed(d, a, b, col, w):
    (x0, y0), (x1, y1) = a, b; n = int(math.hypot(x1 - x0, y1 - y0) / (14 * S)) or 1
    for k in range(0, n, 2):
        d.line([(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n),
                (x0 + (x1 - x0) * (k + 1) / n, y0 + (y1 - y0) * (k + 1) / n)], fill=col, width=w)

for fr in range(int(FPS * DUR)):
    t = fr / FPS
    img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    P = lambda i, v: tuple(c * S for c in xy(i, v))
    prog = ease(min(t / DRAW, 1)) * (len(vals) - 1)
    drawn = [(u, v) for u, v in SMOOTH if u <= prog]
    # baseline: average of the year before Blazy, drawn across the whole chart once shown
    if t > 0.3:
        dashed(d, P(0, BASE), P(len(vals) - 1, BASE), DIM, 3 * S)
        d.text((R * S, P(0, BASE)[1] + 16 * S), "baseline, year before Blazy", font=f(SANS, 28), fill=DIM, anchor="ra")
    # year labels
    for i, dt in enumerate(dates):
        if dt.endswith("-06"):
            d.text((P(i, 0)[0], (B + 60) * S), dt[:4], font=f(SANS, 38), fill=DIM, anchor="mm")
    # Blazy marker
    if prog >= ANN:
        x = P(ANN, 0)[0]; dashed(d, (x, (T + 40) * S), (x, B * S), WHITE, 2 * S)
        x0 = P(ANN, 0)[0]; d.text((x0 + 14 * S, (B - 12) * S), "Blazy joins Chanel", font=f(SANS, 36), fill=WHITE, anchor="ld")
    # line: before Blazy dim, after bright
    pre = [P(u, v) for u, v in drawn if u <= ANN]; post = [P(u, v) for u, v in drawn if u >= ANN]
    if len(pre) > 1: d.line(pre, fill=WHITE, width=9 * S, joint="curve")
    if len(post) > 1: d.line(post, fill=WHITE, width=9 * S, joint="curve")
    # peak dots + % vs baseline average
    for i in PEAKS:
        if prog >= i - 0.01:
            hit = DRAW * (1 - (1 - i / (len(vals) - 1)) ** (1 / 3)) if i < len(vals) - 1 else DRAW
            a = min(max((t - hit) / 0.5, 0.05), 1); x, y = P(i, vals[i]); r = 11 * S * a
            d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE)
            pct = round((vals[i] / BASE - 1) * 100)
            last = i == len(vals) - 1
            d.text((x + (12 * S if last else 0), y - 30 * S), f"+{pct}%", font=f(SANS, 50), fill=(255, 255, 255, int(255 * a)), anchor="rd" if last else "md")
    # headline
    if t > DRAW:
        a = min((t - DRAW) / 0.6, 1); n = HEAD
        d.text((L * S, 40 * S), f"+{n}%", font=f(SERIF, 210), fill=(255, 255, 255, int(255 * a)), anchor="la")
        for j, line in enumerate(["Chanel searches, last 12 months", "vs the year before Blazy"]):
            d.text((L * S, (285 + 52 * j) * S), line, font=f(SANS, 44), fill=(255, 255, 255, int(255 * a)), anchor="la")
    img.resize((W, H), Image.LANCZOS).save(f"{OUT}/frames/{fr:04d}.png")

fr_in = f"{OUT}/frames/%04d.png"
run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", fr_in, *a], check=True)
run("-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", f"{OUT}/chanel-blazy-search-line.mov")
run("-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", f"{OUT}/chanel-blazy-search-line.webm")
run("-filter_complex", "color=black:s=1080x1080:r=30[bg];[bg][0]overlay=shortest=1", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", f"{OUT}/chanel-blazy-search-line-black-bg.mp4")
run("-filter_complex", "color=0x00FF00:s=1080x1080:r=30[bg];[bg][0]overlay=shortest=1", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", f"{OUT}/chanel-blazy-search-line-greenscreen.mp4")
