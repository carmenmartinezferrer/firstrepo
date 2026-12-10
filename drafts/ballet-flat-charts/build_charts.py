# Charts for the FashionUnited "after the ballet flat" piece (Dec 2026).
# Chart 1: search growth by shoe, from DFB's Trendalytics reads of 2 Dec 2026
#          (last 3 months vs same period last year, plus trend trajectory).
# Chart 2: share of each house's looks styled with loafers, DFB Paris SS27
#          tagging (dfb-data/data/SS27/paris, footwear.type == "loafer").
# Usage: python3 build_charts.py <out_dir>  then render with render_png.js
import sys, html, json, glob, os
OUT = sys.argv[1]
PINK, DARK, GREY, INK, MUTED, RULE = '#D6447A', '#3A3A3A', '#A3A3A3', '#222222', '#6B6B6B', '#D9D9D9'
SERIF = "'DM Serif Display', Georgia, serif"
SANS = "'Century Gothic', 'Questrial', 'Avenir', sans-serif"
FONTS = '<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Questrial&display=swap" rel="stylesheet">'
e = html.escape

def hbar(name, title, subtitle, rows, notes, legend=None, fmt=lambda v: f'{v}%'):
    """rows: (label, value, colour, tag or None). Horizontal bars, largest first."""
    W, left, lab_w, right = 1000, 50, 230, 190
    top = 200 if legend else 165
    rh, bh = 62, 34
    vmax = max(r[1] for r in rows)
    plot_w = W - left - lab_w - right
    h = top + rh * len(rows) + 40 + 34 * len(notes)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}">',
         f'<rect width="{W}" height="{h}" fill="#F7F6F4"/>',
         f'<rect width="{W}" height="6" fill="{PINK}"/>',
         f'<text x="{left}" y="74" font-family="{SERIF}" font-size="42" fill="{INK}">{e(title)}</text>',
         f'<text x="{left}" y="116" font-family="{SANS}" font-size="22" fill="{INK}">{e(subtitle)}</text>']
    if legend:
        x = left
        for lab, col in legend:
            p.append(f'<rect x="{x}" y="146" width="18" height="18" rx="3" fill="{col}"/>')
            p.append(f'<text x="{x+28}" y="162" font-family="{SANS}" font-size="20" fill="{INK}">{e(lab)}</text>')
            x += 50 + len(lab) * 11
    bx = left + lab_w
    for i, (lab, v, col, tag) in enumerate(rows):
        y = top + i * rh
        w = max(4, v / vmax * plot_w)
        p.append(f'<text x="{bx-16}" y="{y+bh/2+8}" text-anchor="end" font-family="{SANS}" font-size="23" fill="{INK}">{e(lab)}</text>')
        p.append(f'<path d="M{bx},{y} h{w-4} a4,4 0 0 1 4,4 v{bh-8} a4,4 0 0 1 -4,4 h-{w-4} z" fill="{col}"/>')
        val = f'<tspan font-weight="500">{e(fmt(v))}</tspan>' + (f'<tspan fill="{MUTED}" font-size="19">  {e(tag)}</tspan>' if tag else '')
        p.append(f'<text x="{bx+w+12}" y="{y+bh/2+8}" font-family="{SANS}" font-size="23" fill="{INK}">{val}</text>')
    p.append(f'<line x1="{bx}" y1="{top-12}" x2="{bx}" y2="{top+rh*len(rows)-16}" stroke="{GREY}" stroke-width="1.5"/>')
    for j, n in enumerate(notes):
        p.append(f'<text x="{left}" y="{top+rh*len(rows)+30+j*34}" font-family="{SANS}" font-size="19" fill="{MUTED}">{e(n)}</text>')
    p.append('</svg>')
    svg = '\n'.join(p)
    open(f'{OUT}/{name}.svg', 'w').write(svg)
    open(f'{OUT}/{name}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>body{{margin:0}}</style></head><body>{svg}</body></html>')
    return {'name': name}

COL = {'speeding up': PINK, 'slowing': DARK, 'steady': GREY}
# (shoe, % change, trajectory as read on the platform 2 Dec 2026)
growth = [('Ballet flats', 93, 'slowing'), ('Kitten heels', 50, 'speeding up'), ('Wedge heels', 28, 'slowing'),
          ('Mary Jane heels', 20, 'speeding up'), ('Loafers', 20, 'speeding up'), ('Mary Jane flats', 5, 'steady')]
c1 = hbar('01-search-growth-by-shoe',
          'Kitten heel searches are still speeding up',
          '% change in searches, last three months vs the same months last year',
          [(s, v, COL[t], t) for s, v, t in growth],
          ['Searches as of October 2026, read 2 December 2026. Loafers include men\'s and children\'s searches.',
           'Source: The Data Fashion Brief analysis of weekly search data'],
          legend=[('speeding up', PINK), ('slowing', DARK), ('steady', GREY)], fmt=lambda v: f'+{v}%')

rows = []
for f in glob.glob('/home/user/dfb-data/data/SS27/paris/*.json'):
    d = json.load(open(f)); looks = d['looks']
    l = sum(1 for x in looks if (x.get('footwear') or {}).get('type') == 'loafer')
    if l: rows.append((d['house'], round(100 * l / len(looks))))
rows.sort(key=lambda r: -r[1])
c2 = hbar('02-loafers-by-house',
          'Where the loafer showed up on the Paris runway',
          '% of each house\'s looks styled with loafers, Paris Fashion Week Spring/Summer 2027',
          [(h, v, PINK, None) for h, v in rows],
          ['Houses that showed no loafers are not included.',
           'Source: The Data Fashion Brief runway tagging'])
json.dump([c1, c2], open(f'{OUT}/manifest.json', 'w'))
print(rows)
