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
QD = {"HH": "(more of the big trends, more colour)", "LH": "(fewer of the big trends, more colour)",
      "HL": "(more of the big trends, less colour)", "LL": "(fewer of the big trends, less colour)"}
SRC = "Source: The Data Fashion Brief runway tagging, New York and Paris Fashion Week SS27"
NOTES = ["Mapping how much of each New York and Paris SS27 collection was made of the biggest trends",
         "of its fashion week, and how much of its palette was colour. Each house is compared with its own week."]
EXPLAIN = [("HOW TRENDY", "the % of a house's looks made of the biggest trends I spotted at its fashion week"),
           ("", "New York: wide-leg trouser, midi skirt, slip dress"),
           ("", "Paris: pencil skirt, wide-leg trouser, slip dress, trench coat, bermuda shorts, bomber jacket"),
           ("HOW COLOURFUL", "the % of its palette that is colour, so not black, white, cream, grey or brown")]
def house(name, title, subs, focus=None, explain=()):
    svg, g = chart(title, subs, pts, QL, ("fewer of the big trends", "more of the big trends"), ("less colour", "more colour"), SRC,
                   legend=("New York", "Paris"), focus=focus, explain=explain, qdefs=QD, notes=NOTES)
    write(name, svg)
    svg2, _ = chart(title, subs, pts, QL, ("fewer of the big trends", "more of the big trends"), ("less colour", "more colour"), SRC,
                    legend=("New York", "Paris"), focus=focus, explain=explain, qdefs=QD, notes=NOTES, bare=True)
    os.makedirs("canva", exist_ok=True); write("canva/" + name + "-chart-only", svg2)
    return g
g = house("01-house-matrix-all", ["how trendy and how colourful", "each designer was this season"], [], explain=EXPLAIN)
print({k: len(v) for k, v in g.items()})
house("02-house-matrix-trendy-colourful", ["the designers who followed", "the trends and went colourful"], [], "HH")
house("03-house-matrix-trendy-neutral", ["the designers who followed", "the trends but stayed neutral"], [], "HL")
house("04-house-matrix-own-path-colourful", ["the designers who went their", "own way and went colourful"], [], "LH")
house("05-house-matrix-own-path-neutral", ["the designers who went their", "own way and stayed neutral"], [], "LL")
