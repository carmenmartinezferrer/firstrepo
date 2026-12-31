"""Combined house matrix, New York + Paris SS27, for the 2026 year-end piece.

Each house is placed against the midpoint of its OWN fashion week, because the two
published matrices use different trend lists (NY: wide-leg trouser, midi skirt, slip
dress and smaller silhouettes; Paris: six named pieces). 0 = that week's dividing
line, +1 / -1 = that week's most extreme house on that side.

Paris positions: exact, from drafts/paris-ss27-charts/07-alignment-matrix.svg.
New York positions: read off the published NYFW chart image (dot centres in pixels),
because the NY per-house scores are not stored in either repo. Replace NY with real
scores when the NY workbook is available.
"""
import base64, os, html

PARIS = dict(x0=90, x1=650, y0=20, y1=470, dx=291, dy=282, pts={
 "Lacoste":(650.0,154.3),"Balmain":(606.8,100.6),"Dries Van Noten":(550.8,20.0),"Chanel":(538.0,288.7),
 "Balenciaga":(434.2,369.3),"Loewe":(342.0,174.5),"Lanvin":(316.3,470.0),"Maison Margiela":(301.2,275.2),
 "Stella McCartney":(284.8,241.6),"Chloé":(282.5,355.8),"Valentino":(274.3,140.9),"Isabel Marant":(246.3,315.5),
 "Miu Miu":(175.2,107.3),"Tom Ford":(167.0,295.4),"Celine":(128.5,416.3),"Dior":(90.0,322.2)})
NY = dict(dx=622, dy=1390, pts={
 "Ulla Johnson":(770.3,1164.4),"Cult Gaia":(623.5,1334.1),"Tommy Hilfiger":(770.1,1342.0),"Tory Burch":(807.3,1342.1),
 "Ralph Lauren":(1103.0,1366.5),"Khaite":(918.3,1519.9),"Coach":(1213.9,1544.1),"Conner Ives":(548.3,1269.3),
 "Carolina Herrera":(289.5,1334.1),"Altuzarra":(585.3,1382.5),"Thom Browne":(252.5,1398.7),"Calvin Klein":(326.4,1455.2),
 "Michael Kors":(215.7,1520.0)})

def norm(city):
    xs=[p[0] for p in city["pts"].values()]; ys=[p[1] for p in city["pts"].values()]
    dx,dy=city["dx"],city["dy"]
    out={}
    for h,(x,y) in city["pts"].items():
        nx=(x-dx)/(max(xs)-dx) if x>=dx else (x-dx)/(dx-min(xs))
        ny=(dy-y)/(dy-min(ys)) if y<=dy else (dy-y)/(max(ys)-dy)   # image y grows downward
        out[h]=(nx,ny)
    return out

houses={h:(nx,ny,"Paris") for h,(nx,ny) in norm(PARIS).items()}
houses.update({h:(nx,ny,"New York") for h,(nx,ny) in norm(NY).items()})

W,H=1000,1010
PX0,PX1,PY0,PY1=70,960,190,850
MX,MY=(PX0+PX1)/2,(PY0+PY1)/2
def X(v): return MX+v*(PX1-MX-16)
def Y(v): return MY-v*(MY-PY0-52)
COL={"HH":"#D6447A","HL":"#111114","LH":"#B8963E","LL":"#1B2A4A"}
F="'Century Gothic','Questrial',sans-serif"

OV={  # label nudges after eyeballing: house -> (dx, dy, anchor)
 "Ulla Johnson":(-12,5,"end"),"Conner Ives":(-12,5,"end"),"Altuzarra":(-12,5,"end"),
 "Tommy Hilfiger":(0,25,"middle"),"Stella McCartney":(-12,5,"end"),"Tory Burch":(12,5,"start"),
}
groups={"HH":[],"HL":[],"LH":[],"LL":[]}
p=[]
p.append(f'<rect width="{W}" height="{H}" fill="#F7F6F4"/>')
p.append(f'<text x="40" y="62" font-family="\'DM Serif Display\',Georgia,serif" font-size="40" fill="#222">Who Followed the Season,</text>')
p.append(f'<text x="40" y="106" font-family="\'DM Serif Display\',Georgia,serif" font-style="italic" font-size="40" fill="#222">and Who Went Colourful</text>')
p.append(f'<text x="40" y="140" font-family="{F}" font-size="17" fill="#555">Each house against the midpoint of its own fashion week. Across: share of its looks in the season\'s key pieces.</text>')
p.append(f'<text x="40" y="163" font-family="{F}" font-size="17" fill="#555">Up: share of its palette that is colour, not black, white, cream, grey or brown.</text>')
for (x,y,w,h,c,o) in [(MX,PY0,PX1-MX,MY-PY0,"#D6447A",.07),(PX0,PY0,MX-PX0,MY-PY0,"#B8963E",.08),(MX,MY,PX1-MX,PY1-MY,"#111114",.05),(PX0,MY,MX-PX0,PY1-MY,"#1B2A4A",.08)]:
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" opacity="{o}"/>')
p.append(f'<line x1="{MX}" y1="{PY0}" x2="{MX}" y2="{PY1}" stroke="#cfcac3" stroke-dasharray="3,3"/>')
p.append(f'<line x1="{PX0}" y1="{MY}" x2="{PX1}" y2="{MY}" stroke="#cfcac3" stroke-dasharray="3,3"/>')
for (x,y,t,c,a) in [(MX+10,PY0+24,"TRENDY AND COLOURFUL","#D6447A","start"),(PX0+10,PY0+24,"OWN PATH AND COLOURFUL","#96751f","start"),(MX+10,PY1-12,"TRENDY AND NEUTRAL","#555","start"),(PX0+10,PY1-12,"OWN PATH AND NEUTRAL","#1B2A4A","start")]:
    p.append(f'<text x="{x}" y="{y}" font-family="{F}" font-size="14" font-weight="700" fill="{c}">{t}</text>')
p.append(f'<text x="{PX0}" y="{PY1+26}" font-family="{F}" font-size="15" font-weight="600" fill="#333">Less trendy than its week</text>')
p.append(f'<text x="{PX1}" y="{PY1+26}" text-anchor="end" font-family="{F}" font-size="15" font-weight="600" fill="#333">More trendy than its week</text>')
p.append(f'<text x="{MX}" y="{PY1+26}" text-anchor="middle" font-family="{F}" font-size="13" fill="#777">midpoint of its week</text>')
p.append(f'<text x="{PX0-12}" y="{PY0+4}" transform="rotate(-90 {PX0-12} {PY0+4})" text-anchor="end" font-family="{F}" font-size="15" font-weight="600" fill="#333">More colour</text>')
p.append(f'<text x="{PX0-12}" y="{PY1}" transform="rotate(-90 {PX0-12} {PY1})" font-family="{F}" font-size="15" font-weight="600" fill="#333">More neutral</text>')
for h,(nx,ny,city) in sorted(houses.items(), key=lambda kv:-kv[1][0]):
    g=("HH" if nx>=0 and ny>=0 else "HL" if nx>=0 else "LH" if ny>=0 else "LL"); groups[g].append(f"{h} ({city})")
    x,y=X(nx),Y(ny); c=COL[g]
    if city=="New York": p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{c}"/>')
    else: p.append(f'<rect x="{x-6.5:.1f}" y="{y-6.5:.1f}" width="13" height="13" fill="{c}" transform="rotate(45 {x:.1f} {y:.1f})"/>')
    dx,dy,a=OV.get(h,(12,5,"start") if x<PX1-150 else (-12,5,"end"))
    p.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{a}" font-family="{F}" font-size="15" font-weight="500" fill="#222">{html.escape(h)}</text>')
ly=PY1+62
p.append(f'<circle cx="52" cy="{ly-5}" r="7" fill="#222"/><text x="68" y="{ly}" font-family="{F}" font-size="15" fill="#222">New York</text>')
p.append(f'<rect x="163.5" y="{ly-11.5}" width="13" height="13" fill="#222" transform="rotate(45 170 {ly-5})"/><text x="186" y="{ly}" font-family="{F}" font-size="15" fill="#222">Paris</text>')
p.append(f'<text x="40" y="{ly+34}" font-family="{F}" font-size="14" fill="#555">Colour of the dot shows the group. Each city is scored on its own key pieces, so a house is compared with its own week only.</text>')
p.append(f'<text x="40" y="{ly+58}" font-family="{F}" font-size="14" fill="#555">Source: The Data Fashion Brief runway tagging, New York and Paris Fashion Week SS27</text>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'+"".join(p)+"</svg>"
here=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here,"house-matrix-ny-paris-ss27.svg"),"w",encoding="utf-8").write(svg)
font=base64.b64encode(open(os.path.join(here,"../../reference-articles/DMSerifDisplay-Regular.ttf"),"rb").read()).decode()
qp=os.environ.get("QUESTRIAL","")   # optional stand-in for Century Gothic when it is not installed
q=("@font-face{font-family:'Questrial';src:url(data:font/woff2;base64,"+base64.b64encode(open(qp,"rb").read()).decode()+")}") if qp and os.path.exists(qp) else ""
open(os.path.join(here,"house-matrix-ny-paris-ss27.html"),"w",encoding="utf-8").write(f"<html><head><meta charset='utf-8'><style>@font-face{{font-family:'DM Serif Display';src:url(data:font/ttf;base64,{font})}}{q}body{{margin:0}}</style></head><body>{svg}</body></html>")
for g,v in groups.items(): print(g,len(v),v)
