"""DFB-branded quadrant chart, same look as drafts/paris-ss27-charts (white ground, lowercase
Playfair Display title, grey Questrial/Century Gothic subtitle, pink/black/gold/navy groups)."""
import html
PINK, INK, MUTED = '#D6447A', '#222222', '#6B6B6B'
SERIF = "'Playfair Display', Georgia, serif"
SANS = "'Century Gothic', 'Questrial', 'Avenir', sans-serif"
COL = {"HH": PINK, "HL": "#111114", "LH": "#B8963E", "LL": "#1B2A4A"}
LABCOL = {"HH": PINK, "HL": "#555", "LH": "#96751f", "LL": "#1B2A4A"}
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;1,500&family=Questrial&display=swap" rel="stylesheet">'
W = 1000
FS = 17

def _tw(s, fs=FS): return len(s) * fs * 0.54

def chart(title, subtitles, pts, qlabels, xends, yends, source, xdiv=0.0, ydiv=0.0,
          xticks=(), yticks=(), legend=None, notes=(), plot_h=640, overrides=None, focus=None, title_size=60, explain=(), qdefs=None, bare=False):
    """pts: list of dict(name, x, y, hollow=False). xdiv/ydiv: divider values in data units."""
    overrides = overrides or {}
    titles = [title] if isinstance(title, str) else list(title)
    lh = round(title_size * 1.1)
    toff = lh * (len(titles) - 1) + (title_size - 56)
    eoff = (30 * len(explain) + 14) if explain else 0
    top = 150 + toff + 34 * (len(subtitles) - 1) + eoff
    if bare: top = eoff + 6
    L, R = 150, 930
    T, B = top + 40, top + 40 + plot_h
    xs = [p['x'] for p in pts] + [xdiv]; ys = [p['y'] for p in pts] + [ydiv]
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    padx, pady = 22, 64
    def X(v): return L + padx + (v - xmin) / (xmax - xmin) * (R - L - 2 * padx)
    def Y(v): return B - pady - (v - ymin) / (ymax - ymin) * (B - T - 2 * pady)
    dx_, dy_ = X(xdiv), Y(ydiv)
    H = B + 70 + (0 if (xticks or yticks) else 50) + (34 if legend else 0) + (-6 if bare else 26 * len(notes) + 66)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
         ]
    for i, t in enumerate([] if bare else titles):
        p.append(f'<text x="50" y="{64 + title_size // 4 + (title_size - 56) // 2 + lh * i}" font-family="{SERIF}" font-weight="700" font-size="{title_size}" fill="{INK}">{html.escape(t)}</text>')
    for i, s in enumerate([] if bare else subtitles):
        p.append(f'<text x="50" y="{124 + toff + 34 * i}" font-family="{SANS}" font-size="25" fill="{MUTED}">{html.escape(s)}</text>')
    ey0 = 124 + toff + 34 * len(subtitles) + 10
    if bare: ey0 = 30
    for i, (lab, txt) in enumerate(explain):
        lab_t = f'<tspan font-weight="700" fill="{PINK}">{html.escape(lab)}</tspan> ' if lab else ''
        p.append(f'<text x="{50 if lab else 74}" y="{ey0 + 30 * i}" font-family="{SANS}" font-size="19" fill="#333">{lab_t}{html.escape(txt)}</text>')
    for (x, y, w, h, c, o) in [(dx_, T, R - dx_, dy_ - T, PINK, .07), (L, T, dx_ - L, dy_ - T, "#B8963E", .08),
                               (dx_, dy_, R - dx_, B - dy_, "#111114", .05), (L, dy_, dx_ - L, B - dy_, "#1B2A4A", .08)]:
        p.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{c}" opacity="{o}"/>')
    p.append(f'<line x1="{dx_:.0f}" y1="{T}" x2="{dx_:.0f}" y2="{B}" stroke="#cfcac3" stroke-dasharray="3,3"/>')
    p.append(f'<line x1="{L}" y1="{dy_:.0f}" x2="{R}" y2="{dy_:.0f}" stroke="#cfcac3" stroke-dasharray="3,3"/>')
    boxes = []
    for key, (x, y, anchor) in {"LH": (L + 10, T + 26, "start"), "HH": (R - 10, T + 26, "end"),
                                "LL": (L + 10, B - 14, "start"), "HL": (R - 10, B - 14, "end")}.items():
        t = qlabels[key]
        lc = LABCOL[key] if focus in (None, key) else "#B5B5B5"
        p.append(f'<text x="{x:.0f}" y="{y}" text-anchor="{anchor}" font-family="{SANS}" font-size="16" font-weight="700" fill="{lc}">{html.escape(t)}</text>')
        w = _tw(t, 16) * 1.12
        if qdefs:
            dy2 = y + 19 if key in ("LH", "HH") else y - 21
            p.append(f'<text x="{x:.0f}" y="{dy2}" text-anchor="{anchor}" font-family="{SANS}" font-size="14" fill="{lc if focus in (None, key) else "#B5B5B5"}">{html.escape(qdefs[key])}</text>')
            w = max(w, _tw(qdefs[key], 14))
            boxes.append((x if anchor == "start" else x - w, min(y, dy2) - 16, x + w if anchor == "start" else x, max(y, dy2) + 5))
        else:
            boxes.append((x if anchor == "start" else x - w, y - 16, x + w if anchor == "start" else x, y + 4))
    for v, lab in xticks:
        p.append(f'<text x="{X(v):.0f}" y="{B + 24}" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{MUTED}">{html.escape(lab)}</text>')
    for v, lab in yticks:
        p.append(f'<text x="{L - 10}" y="{Y(v) + 5:.0f}" text-anchor="end" font-family="{SANS}" font-size="15" fill="{MUTED}">{html.escape(lab)}</text>')
    ey = B + (50 if xticks else 28)
    if xticks or yticks:
        p.append(f'<text x="{L}" y="{ey}" font-family="{SANS}" font-size="17" font-weight="600" fill="#333">{html.escape(xends[0])}</text>')
        p.append(f'<text x="{R}" y="{ey}" text-anchor="end" font-family="{SANS}" font-size="17" font-weight="600" fill="#333">{html.escape(xends[1])}</text>')
        p.append(f'<text x="{L}" y="{T - 10}" font-family="{SANS}" font-size="17" font-weight="600" fill="#333">{html.escape(yends[1])}</text>')
    else:
        AC = "#333"
        ax = L - 34            # vertical arrow, left of the plot
        p.append(f'<line x1="{ax}" y1="{T + 12}" x2="{ax}" y2="{B - 12}" stroke="{AC}" stroke-width="2"/>')
        p.append(f'<path d="M{ax - 8} {T + 14} L{ax} {T} L{ax + 8} {T + 14} Z" fill="{AC}"/>')
        p.append(f'<path d="M{ax - 8} {B - 14} L{ax} {B} L{ax + 8} {B - 14} Z" fill="{AC}"/>')
        p.append(f'<text x="{ax + 8}" y="{T - 14}" text-anchor="end" font-family="{SANS}" font-size="19" font-weight="700" fill="{AC}">{html.escape(yends[1])}</text>')
        p.append(f'<text x="{ax + 8}" y="{B + 26}" text-anchor="end" font-family="{SANS}" font-size="19" font-weight="700" fill="{AC}">{html.escape(yends[0])}</text>')
        ay = B + 46            # horizontal arrow, under the plot
        p.append(f'<line x1="{L + 12}" y1="{ay}" x2="{R - 12}" y2="{ay}" stroke="{AC}" stroke-width="2"/>')
        p.append(f'<path d="M{L + 14} {ay - 8} L{L} {ay} L{L + 14} {ay + 8} Z" fill="{AC}"/>')
        p.append(f'<path d="M{R - 14} {ay - 8} L{R} {ay} L{R - 14} {ay + 8} Z" fill="{AC}"/>')
        p.append(f'<text x="{L}" y="{ay + 30}" font-family="{SANS}" font-size="19" font-weight="700" fill="{AC}">{html.escape(xends[0])}</text>')
        p.append(f'<text x="{R}" y="{ay + 30}" text-anchor="end" font-family="{SANS}" font-size="19" font-weight="700" fill="{AC}">{html.escape(xends[1])}</text>')
        ey = ay + 30
    groups = {"HH": [], "HL": [], "LH": [], "LL": []}
    placed = [(X(q['x']) - 9, Y(q['y']) - 9, X(q['x']) + 9, Y(q['y']) + 9) for q in pts] + boxes
    def hit(b): return sum(1 for o in placed if not (b[2] < o[0] or b[0] > o[2] or b[3] < o[1] or b[1] > o[3]))
    for q in sorted(pts, key=lambda q: -q['x']):
        x, y = X(q['x']), Y(q['y'])
        g = ("HH" if q['x'] >= xdiv and q['y'] >= ydiv else "HL" if q['x'] >= xdiv else "LH" if q['y'] >= ydiv else "LL")
        groups[g].append(q['name']); c = COL[g]
        if focus and g != focus:
            if q.get('hollow'): p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#FFFFFF" stroke="#C9C9C9" stroke-width="3"/>')
            else: p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="#C9C9C9"/>')
            continue
        if q.get('hollow'): p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#FFFFFF" stroke="{c}" stroke-width="3"/>')
        else: p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{c}"/>')
        w = _tw(q['name'])
        cands = [(12, 6, "start"), (-12, 6, "end"), (0, -13, "middle"), (0, 25, "middle"), (12, -8, "start"), (12, 20, "start"), (-12, -8, "end"), (-12, 20, "end")]
        if q['name'] in overrides: cands = [overrides[q['name']]]
        best = None
        for dx, dy, a in cands:
            x0 = x + dx if a == "start" else x + dx - w if a == "end" else x - w / 2
            b = (x0, y + dy - 15, x0 + w, y + dy + 4)
            if b[0] < L + 4 or b[2] > R - 4: continue
            h = hit(b)
            if best is None or h < best[0]: best = (h, dx, dy, a, b)
            if h == 0: break
        _, dx, dy, a, b = best; placed.append(b)
        p.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{a}" font-family="{SANS}" font-size="{FS}" font-weight="500" fill="{INK}">{html.escape(q["name"])}</text>')
    yy = ey + 40
    if legend:
        p.append(f'<circle cx="58" cy="{yy - 6}" r="7.5" fill="{INK}"/><text x="74" y="{yy}" font-family="{SANS}" font-size="17" fill="{INK}">{html.escape(legend[0])}</text>')
        lx = 74 + _tw(legend[0]) + 40
        p.append(f'<circle cx="{lx}" cy="{yy - 6}" r="6" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/><text x="{lx + 16}" y="{yy}" font-family="{SANS}" font-size="17" fill="{INK}">{html.escape(legend[1])}</text>')
        yy += 34
    for n in ([] if bare else notes):
        p.append(f'<text x="50" y="{yy}" font-family="{SANS}" font-size="17" fill="{MUTED}">{html.escape(n)}</text>'); yy += 26
    if not bare: p.append(f'<text x="40" y="{H - 24}" font-family="{SANS}" font-size="20" fill="{INK}">{html.escape(source)}</text>')
    p.append('</svg>')
    return '\n'.join(p), groups

def write(name, svg):
    open(name + '.svg', 'w', encoding='utf-8').write(svg)
    open(name + '.html', 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>body{{margin:0;background:#fff}}</style></head><body>{svg}</body></html>')
