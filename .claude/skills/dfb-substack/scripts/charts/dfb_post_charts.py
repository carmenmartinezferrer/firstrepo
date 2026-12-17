"""DFB Substack post charts (Chanel post, 4 Dec 2026, Carmen-approved look).

Three chart types, all on a white background, sentence-case DM Serif Display titles,
Century Gothic (Questrial fallback) labels in #222, pink #D6447A for the lead, black #111114
for the comparison, a subtitle that states the unit, a one-line chart note and a source line.
No em or en dashes, no decimal percentages.

Usage:
    python dfb_post_charts.py spec.json outdir/      # writes one .html per chart
    node render.js outdir/                           # writes the .png files (2x)

spec.json is a list of charts. Kinds:

  {"kind": "line", "name": "chart-1", "title": "...", "subtitle": "...", "note": "...", "source": "...",
   "lead_name": "Chanel", "compare_name": "Dior",
   "weeks": ["2024-12-01", ...], "lead": [61, ...], "compare": [78, ...],
   "smooth": 5,                      # centred moving average in weeks (1 = none), say so in the subtitle
   "marks": [["2024-12-08", "Blazy named"], ...]}   # vertical dashed event lines
   Both series must come from ONE Google Trends comparison (same 0 to 100 scale).
   Compute the note's numbers from the raw weekly data, never from the smoothed line.

  {"kind": "bubbles", "name": "chart-3", "title": "...", "subtitle": "...", "note": "...", "source": "...",
   "items": [{"name": "Chanel Maxi Flap", "change": "up 2,285%", "volume": "about 11,000 a week",
              "multiple": 23.85, "colour": "#D6447A"}, ...]}
   Bubble AREA is proportional to "multiple" (this year / last year). The first item is the big
   centre bubble, the others cluster around it at uneven angles (Carmen: "messy, like a bubble chart").

  {"kind": "bars", "name": "chart-4", "title": "...", "subtitle": "...", "note": "...", "source": "...",
   "bars": [{"label": "2024", "sub": "full year", "value": -4}, ...]}
   Positive bars pink, negative bars black with the value written inside ("down 4%").
   Optional chart-level "plain": true writes shares without the plus sign ("70%" instead of "+70%").

  {"kind": "timeline", "name": "chart-5", "title": "...", "subtitle": "...", "note": "...", "source": "...",
   "lead_name": "Chanel", "compare_name": "Other brands", "start": "2025-11-15", "end": "2026-12-15",
   "events": [{"date": "2025-12-02", "side": "above", "label": "...", "sub": "...", "level": 0}, ...]}
   Lead brand above the line in pink, others below in black (grey "#999" for context like a word being
   coined). Never label a brand as humanwashing unless a source shows it: say what happened (a backlash,
   doubts about AI) and cite it.
"""
import json, math, sys, datetime, os

PINK, BLACK, INK = "#D6447A", "#111114", "#222"

def page(title, subtitle, legend, svg, note, source):
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Questrial&display=swap" rel="stylesheet">
<style>body{{margin:0;background:#fff}} #c{{width:960px;background:#fff;padding:34px 30px 26px;box-sizing:border-box;font-family:"Century Gothic",Questrial,sans-serif;color:{INK}}}
h1{{font-family:"DM Serif Display",serif;font-weight:400;font-size:34px;margin:0 0 6px}} .sub{{font-size:15px;margin:0 0 14px}}
.leg{{font-size:15px;font-weight:500;margin:0 0 4px}} .dot{{display:inline-block;width:12px;height:12px;border-radius:6px;margin:0 6px 0 0;vertical-align:-1px}}
svg text{{font-family:"Century Gothic",Questrial,sans-serif;fill:{INK}}} .lab{{font-size:12px}} .mark{{font-size:11.5px;font-weight:500}}
.n{{font-size:17px;font-weight:500}} .v{{font-size:13px}} .val{{font-size:22px;font-weight:500}} .blab{{font-size:16px;font-weight:500}} .bsub{{font-size:13px}}
.big{{font-family:"DM Serif Display",serif!important;font-size:44px;fill:#fff!important}} .w{{fill:#fff!important}}
.note{{font-size:15px;font-weight:500;margin:10px 0 0}} .src{{font-size:11px;margin-top:8px;color:#555}}</style></head><body><div id="c">
<h1>{title}</h1><p class="sub">{subtitle}</p>{legend}{svg}<p class="note">{note}</p><p class="src">{source}</p></div></body></html>'''

def line(c):
    W = [datetime.date.fromisoformat(w) for w in c["weeks"]]; n = len(W); k = c.get("smooth", 1) // 2
    def sm(L): return [sum(L[max(0, i-k):i+k+1]) / len(L[max(0, i-k):i+k+1]) for i in range(n)]
    x0, x1, y0, y1 = 56, 860, 40, 300
    xp = lambda i: x0 + i / (n - 1) * (x1 - x0); yp = lambda v: y1 - v / 100 * (y1 - y0)
    def path(L):
        P = [(xp(i), yp(v)) for i, v in enumerate(sm(L))]; d = f"M{P[0][0]:.1f},{P[0][1]:.1f}"
        for i in range(n - 1):
            p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, n-1)]
            d += f" C{p1[0]+(p2[0]-p0[0])/6:.1f},{p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f},{p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f},{p2[1]:.1f}"
        return d
    s = "".join(f'<line x1="{x0}" y1="{yp(v)}" x2="{x1}" y2="{yp(v)}" stroke="#D9D6D1" stroke-dasharray="2,3"/><text x="{x0-8}" y="{yp(v)+4}" text-anchor="end" class="lab">{v}</text>' for v in (0, 50, 100))
    for j, (d, lab) in enumerate(c.get("marks", [])):
        dd = datetime.date.fromisoformat(d); i = min(range(n), key=lambda q: abs((W[q]-dd).days)); yy = 30 if j % 2 == 0 else 16
        s += f'<line x1="{xp(i):.1f}" y1="{yy+4}" x2="{xp(i):.1f}" y2="{y1}" stroke="#999" stroke-dasharray="3,3"/><text x="{xp(i):.1f}" y="{yy}" text-anchor="middle" class="mark">{lab}</text>'
    s += f'<path d="{path(c["compare"])}" fill="none" stroke="{BLACK}" stroke-width="2.2"/><path d="{path(c["lead"])}" fill="none" stroke="{PINK}" stroke-width="3"/>'
    seen = set(); ticks = []
    for i, w in enumerate(W):
        if (w.year, w.month) not in seen: seen.add((w.year, w.month)); ticks.append((i, w))
    for i, w in ticks[::3]:
        s += f'<text x="{xp(i):.1f}" y="322" text-anchor="middle" class="lab">{w.strftime("%b")} ’{w.strftime("%y")}</text>'
    leg = f'<p class="leg"><span class="dot" style="background:{PINK}"></span>{c["lead_name"]} &nbsp;&nbsp; <span class="dot" style="background:{BLACK}"></span>{c["compare_name"]}</p>'
    return page(c["title"], c["subtitle"], leg, f'<svg viewBox="0 0 900 340" width="900" height="340">{s}</svg>', c["note"], c["source"])

def _img(path):
    """Cutout PNG (transparent background) as a data URI, plus its aspect ratio."""
    from PIL import Image
    import base64
    w, h = Image.open(path).size
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode(), w / h

def bubbles(c):
    """Optional per item: "image" = path to a background-free PNG (scripts/charts/cutout.py).
    The lead item's image sits inside its bubble above the numbers; the others sit beside their bubble."""
    it = c["items"]; R = 175; cx, cy = 300, 250; big = it[0]
    s = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{big.get("colour", PINK)}"/>'
    dy = 0
    if big.get("image"):
        uri, ar = _img(big["image"]); ih = 105; iw = ih * ar
        if iw > 170: iw = 170; ih = iw / ar
        s += f'<image href="{uri}" x="{cx-iw/2:.1f}" y="{cy-25-ih:.1f}" width="{iw:.1f}" height="{ih:.1f}"/>'; dy = 40
    s += f'<text x="{cx}" y="{cy-8+dy}" text-anchor="middle" class="big">{round(big["multiple"])}x</text><text x="{cx}" y="{cy+30+dy}" text-anchor="middle" class="n w">{big["name"]}</text><text x="{cx}" y="{cy+54+dy}" text-anchor="middle" class="n w">{big["change"]}</text><text x="{cx}" y="{cy+76+dy}" text-anchor="middle" class="v w">{big["volume"]}</text>'
    angles = [-32, 14, 58, -70, 95]
    for o, a in zip(it[1:], angles):
        r = R * math.sqrt(o["multiple"] / big["multiple"]); d = R + r + 5; t = math.radians(a)
        x, y = cx + d * math.cos(t), cy + d * math.sin(t)
        lx = x + r + 12
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{o.get("colour", PINK)}"/>'
        if o.get("image"):
            uri, ar = _img(o["image"]); ih = 80; iw = ih * ar
            s += f'<image href="{uri}" x="{lx:.1f}" y="{y-ih/2:.1f}" width="{iw:.1f}" height="{ih:.1f}"/>'; lx += iw + 12
        s += f'<text x="{lx:.1f}" y="{y-6:.1f}" class="n">{o["name"]}, {o["change"]}</text><text x="{lx:.1f}" y="{y+16:.1f}" class="v">{o["volume"]}</text>'
    return page(c["title"], c["subtitle"], "", f'<svg viewBox="0 0 900 500" width="900" height="500">{s}</svg>', c["note"], c["source"])

def bars(c):
    """Optional per bar: "colour" (e.g. black for context bars next to a pink lead). Scale fits the tallest bar."""
    b = c["bars"]; base = 190; sc = min(9, 150 / max(abs(o["value"]) for o in b)); bw = 150; xs = [170 + i * (560 / max(1, len(b) - 1)) for i in range(len(b))]
    s = f'<line x1="40" y1="{base}" x2="860" y2="{base}" stroke="{INK}"/>'
    gap = 72 if any(o["value"] < 0 for o in b) else 38
    for o, x in zip(b, xs):
        v = o["value"]; h = abs(v) * sc; y = base - h if v > 0 else base
        s += f'<rect x="{x-bw/2}" y="{y}" width="{bw}" height="{h}" fill="{o.get("colour", PINK if v > 0 else BLACK)}"/>'
        s += (f'<text x="{x}" y="{y-12}" text-anchor="middle" class="val">{"" if c.get("plain") else "+"}{v}%</text>' if v > 0 else (f'<text x="{x}" y="{y+h/2+8}" text-anchor="middle" class="val w">down {abs(v)}%</text>' if h >= 34 else f'<text x="{x}" y="{y+h+28}" text-anchor="middle" class="val">down {abs(v)}%</text>'))
        s += f'<text x="{x}" y="{base+gap}" text-anchor="middle" class="blab">{o["label"]}</text><text x="{x}" y="{base+gap+20}" text-anchor="middle" class="bsub">{o.get("sub","")}</text>'
    return page(c["title"], c["subtitle"], "", f'<svg viewBox="0 0 900 {base+gap+40}" width="900" height="{base+gap+40}">{s}</svg>', c["note"], c["source"])

def timeline(c):
    """Events on one horizontal axis: lead brand above (pink), others below (black, or grey for context).
    Each event: {"date": "2025-12-02", "side": "above"|"below", "label": "...", "sub": "...", "colour": optional,
    "level": 0|1|2 to stagger labels that sit close together, "anchor": optional start|middle|end}.
    Below-side connectors start under the month labels so they never cross them."""
    d0 = datetime.date.fromisoformat(c["start"]); d1 = datetime.date.fromisoformat(c["end"])
    x0, x1, ym = 40, 860, 185; span = (d1 - d0).days
    xp = lambda d: x0 + (datetime.date.fromisoformat(d) - d0).days / span * (x1 - x0)
    s = f'<line x1="{x0}" y1="{ym}" x2="{x1}" y2="{ym}" stroke="{INK}" stroke-width="1.5"/>'
    m = d0.replace(day=1)
    while m <= d1:
        x = xp(m.isoformat())
        if x >= x0: s += f'<line x1="{x:.1f}" y1="{ym-5}" x2="{x:.1f}" y2="{ym+5}" stroke="{INK}"/><text x="{x:.1f}" y="{ym+22}" text-anchor="middle" class="lab">{m.strftime("%b")} \u2019{m.strftime("%y")}</text>'
        m = (m.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
    for e in c["events"]:
        x = xp(e["date"]); up = e["side"] == "above"; lv = e.get("level", 0)
        col = e.get("colour", PINK if up else BLACK)
        ty = ym - 70 - lv * 55 if up else ym + 75 + lv * 55
        s += f'<line x1="{x:.1f}" y1="{ym if up else ym + 32}" x2="{x:.1f}" y2="{ty + (14 if up else -30)}" stroke="{col}" stroke-dasharray="2,3"/><circle cx="{x:.1f}" cy="{ym}" r="7" fill="{col}"/>'
        anchor = e.get("anchor") or ("start" if x < 120 else ("end" if x > 780 else "middle"))
        s += f'<text x="{x:.1f}" y="{ty-10 if up else ty}" text-anchor="{anchor}" class="n">{e["label"]}</text><text x="{x:.1f}" y="{ty+8 if up else ty+18}" text-anchor="{anchor}" class="v">{e.get("sub","")}</text>'
    h = max([ym + 75 + e.get("level", 0) * 55 + 30 for e in c["events"] if e["side"] == "below"] + [ym + 40])
    leg = f'<p class="leg"><span class="dot" style="background:{PINK}"></span>{c["lead_name"]} &nbsp;&nbsp; <span class="dot" style="background:{BLACK}"></span>{c["compare_name"]}</p>'
    return page(c["title"], c["subtitle"], leg, f'<svg viewBox="0 0 900 {h}" width="900" height="{h}">{s}</svg>', c["note"], c["source"])

if __name__ == "__main__":
    spec, out = json.load(open(sys.argv[1])), sys.argv[2]; os.makedirs(out, exist_ok=True)
    for c in spec:
        html = {"line": line, "bubbles": bubbles, "bars": bars, "timeline": timeline}[c["kind"]](c)
        assert "–" not in html and "—" not in html, "no en or em dashes"
        open(os.path.join(out, c["name"] + ".html"), "w").write(html); print("wrote", c["name"])
