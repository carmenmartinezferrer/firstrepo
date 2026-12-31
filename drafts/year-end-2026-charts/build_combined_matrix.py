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
