# Charts for the FashionUnited "after the ballet flat" piece (Dec 2026).
# Standard DFB bar chart: bar_chart() copied from
# .claude/skills/trendalytics-forecast-decode/scripts/build_charts.py (same as
# runway-decode-trends/scripts/build_bar_charts_paris_ss27.py, plus sub-labels).
# Chart 1: search growth by shoe, DFB's Trendalytics reads of 2 Dec 2026
#          (last 3 months vs same period last year) with the trend trajectory.
# Chart 2: share of each house's looks styled with loafers, DFB Paris SS27
#          tagging (dfb-data/data/SS27/paris, footwear.type == "loafer").
# Usage: python3 build_charts.py <out_dir>
#        NODE_PATH=$(npm root -g) node ../../.claude/skills/runway-decode-trends/scripts/render_png.js <out_dir> <out_dir>
import sys, html, json, glob, re
sys.dont_write_bytecode = True
OUT = sys.argv[1]

PINK, DARK, INK, MUTED = '#D6447A', '#3A3A3A', '#222222', '#6B6B6B'
SERIF = "'Playfair Display', Georgia, serif"
SANS = "'Century Gothic', 'Questrial', 'Avenir', sans-serif"

def wrap(label, n=14):
    parts = re.findall(r'[^\s/-]+[/-]?|\s+', label)
    toks = [' ' if t.isspace() else t for t in parts]
    lines, cur = [], ''
    for t in toks:
        if t == ' ':
            cur += ' '; continue
        if cur.strip() and len(cur.rstrip() + ('' if cur.endswith(('/', '-')) else ' ') + t) > n:
            lines.append(cur.strip()); cur = t
        else:
            cur = cur + t
    lines.append(cur.strip())
    return lines

def bar_chart(name, title, subtitle, items, source, fmt=lambda v: f'{round(v)}%', highlight=0, sub=None):
    """items: list of (label, value). One bar pink (index `highlight`), rest dark.
    sub: optional list of muted sub-labels under each label."""
    n = len(items)
    W = max(1000, 100 + n * 150, 110 + len(title) * 31)
    top, plot_h, left, right = 175, 360, 50, 50
    base = top + plot_h
    slot = min((W - left - right) / n, 165)
    x0 = (W - slot * n) / 2
    bw = min(150, slot * 0.84)
    vmax = max(v for _, v in items)
    wn = max(8, int(slot / 12.5))
    vs = min(42, round(slot * 0.34))
    label_lines = max(len(wrap(l, wn)) for l, _ in items)
    sub_lines = max(len(wrap(s, wn + 2)) for s in sub) if sub else 0
    h = base + 46 + label_lines * 31 + sub_lines * 24 + 80
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}">',
         f'<rect width="{W}" height="{h}" fill="#FFFFFF"/>',
         f'<text x="{left}" y="78" font-family="{SERIF}" font-weight="700" font-size="56" fill="{INK}">{html.escape(title)}</text>',
         f'<text x="{left}" y="124" font-family="{SANS}" font-size="25" fill="{MUTED}">{html.escape(subtitle)}</text>']
    for i, (lab, v) in enumerate(items):
        cx = x0 + slot * (i + 0.5)
        bh = (v / vmax) * (plot_h - 70)
        col = PINK if i == highlight else DARK
        p.append(f'<rect x="{cx-bw/2:.1f}" y="{base-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}"/>')
        p.append(f'<text x="{cx:.1f}" y="{base-bh-14:.1f}" text-anchor="middle" font-family="{SANS}" font-size="{vs}" fill="{INK}">{html.escape(fmt(v))}</text>')
        for j, line in enumerate(wrap(lab, wn)):
            p.append(f'<text x="{cx:.1f}" y="{base+44+j*31}" text-anchor="middle" font-family="{SANS}" font-size="25" fill="{INK}">{html.escape(line)}</text>')
        if sub:
            for k, line in enumerate(wrap(sub[i], wn + 2)):
                p.append(f'<text x="{cx:.1f}" y="{base+44+label_lines*31+k*24-4}" text-anchor="middle" font-family="{SANS}" font-size="19" fill="{MUTED}">{html.escape(line)}</text>')
    p.append(f'<line x1="{x0-10:.1f}" y1="{base}" x2="{x0+slot*n+10:.1f}" y2="{base}" stroke="#BDBDBD" stroke-width="1.5"/>')
    p.append(f'<text x="{left-10}" y="{h-30}" font-family="{SANS}" font-size="20" fill="{INK}">{html.escape(source)}</text>')
    p.append('</svg>')
    return name, '\n'.join(p), h

charts = []
# (shoe, % change, trajectory as read on the platform 2 Dec 2026)
growth = [('ballet flats', 93, 'slowing'), ('kitten heels', 50, 'speeding up'), ('wedge heels', 28, 'slowing'),
          ('Mary Jane heels', 20, 'speeding up'), ('loafers', 20, 'speeding up, all genders'), ('Mary Jane flats', 5, 'steady')]
charts.append(bar_chart('01-search-growth-by-shoe', 'kitten heels are still speeding up',
    '% change in searches, last three months vs the same months last year',
    [(s, v) for s, v, _ in growth],
    'Source: The Data Fashion Brief analysis of weekly search data, read 2 December 2026',
    fmt=lambda v: f'+{v}%', highlight=1, sub=[t for _, _, t in growth]))

rows = []
for f in glob.glob('/home/user/dfb-data/data/SS27/paris/*.json'):
    d = json.load(open(f)); looks = d['looks']
    l = sum(1 for x in looks if (x.get('footwear') or {}).get('type') == 'loafer')
    if l: rows.append((d['house'], 100 * l / len(looks)))
rows.sort(key=lambda r: -r[1])
charts.append(bar_chart('02-loafers-by-house', 'where the loafer walked in paris',
    "% of each house's looks styled with loafers, houses with no loafers left out",
    rows, 'Source: The Data Fashion Brief runway tagging, Paris Fashion Week SS27', highlight=0))

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Questrial&display=swap" rel="stylesheet">'
for name, svg, h in charts:
    open(f'{OUT}/{name}.svg', 'w').write(svg)
    open(f'{OUT}/{name}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>body{{margin:0;background:#fff}}</style></head><body>{svg}</body></html>')
json.dump([{'name': n} for n, _, _ in charts], open(f'{OUT}/manifest.json', 'w'))
