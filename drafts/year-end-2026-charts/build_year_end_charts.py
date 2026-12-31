"""Year-end 2026 charts in DFB branding.
1. House matrix, New York + Paris SS27 (positions from build_combined_matrix.py: each house against its own week).
2. Trend coverage map from the Drive sheet "Trend coverage 2025 vs 2026" (DFB Inbox, pulled 31 Dec 2026):
   posts on X by 10 fashion publications and average likes per post, 2026 against 2025.
   Only terms with 30 or more posts in both years. 'lace' is left out: its count includes lace-up posts."""
import math, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dfb_quadrant import chart, write
import build_combined_matrix as M

pts = [dict(name=h, x=nx, y=ny, hollow=(city == "Paris")) for h, (nx, ny, city) in M.houses.items()]
QL = {"HH": "TRENDY & COLOURFUL", "LH": "OWN PATH & COLOURFUL", "HL": "TRENDY & NEUTRAL", "LL": "OWN PATH & NEUTRAL"}
SRC = "Source: The Data Fashion Brief runway tagging, New York and Paris Fashion Week SS27"
def house(name, title, subs, focus=None):
    svg, g = chart(title, subs, pts, QL, ("Less trendy", "More trendy"), ("More neutral", "More colour"), SRC,
                   legend=("New York", "Paris"), focus=focus)
    write(name, svg); return g
g = house("01-house-matrix-all", ["the trend followers", "went colourful too"],
    ["each house against the midpoint of its own fashion week", "across: % of its looks in the season's key pieces, up: % of its palette in colour"])
print({k: len(v) for k, v in g.items()})
house("02-house-matrix-trendy-colourful", "all in on the season",
    ["more of the season's key pieces than their fashion week,", "and more colour in the palette too"], "HH")
house("03-house-matrix-trendy-neutral", "the shapes without the colour",
    ["more of the season's key pieces than their fashion week,", "but less colour in the palette"], "HL")
house("04-house-matrix-own-path-colourful", "colour, on their own terms",
    ["fewer of the season's key pieces than their fashion week,", "but more colour in the palette"], "LH")
house("05-house-matrix-own-path-neutral", "doing their own thing",
    ["fewer of the season's key pieces than their fashion week,", "and less colour in the palette"], "LL")

