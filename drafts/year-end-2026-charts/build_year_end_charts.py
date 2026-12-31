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
svg, g = chart("who followed the season",
    ["each house against the midpoint of its own fashion week", "across: % of its looks in the season's key pieces, up: % of its palette in colour"],
    pts, {"HH": "TRENDY & COLOURFUL", "LH": "OWN PATH & COLOURFUL", "HL": "TRENDY & NEUTRAL", "LL": "OWN PATH & NEUTRAL"},
    ("Less trendy", "More trendy"), ("More neutral", "More colour"),
    "Source: The Data Fashion Brief runway tagging, New York and Paris Fashion Week SS27",
    legend=("New York", "Paris"))
write("01-house-matrix-ny-paris-ss27", svg); print({k: len(v) for k, v in g.items()})

# term: (posts 2025, posts 2026, avg likes 2025, avg likes 2026), copied from the sheet
T = {"quiet luxury": (63, 63, 69.0, 23.1), "minimalism": (53, 47, 70.6, 11.7), "brooch": (40, 45, 7.9, 38.6),
     "Y2K": (78, 91, 17.9, 72.4), "slip dress": (38, 50, 7.1, 51.6), "trench coat": (75, 65, 13.0, 8.6),
     "vintage": (326, 408, 30.3, 20.6), "satin": (34, 91, 21.3, 92.0), "feathers": (44, 99, 36.9, 157.1),
     "cutout": (92, 39, 95.7, 13.5), "sequins": (112, 61, 11.5, 13.1), "suede": (220, 173, 13.3, 9.3),
     "stripes": (64, 108, 9.5, 89.3), "tailoring": (149, 105, 106.3, 96.4), "silk": (56, 98, 8.2, 42.7),
     "preppy": (65, 32, 8.7, 45.3), "purple": (36, 67, 10.1, 108.5), "boho": (103, 73, 11.7, 23.0),
     "butter yellow": (68, 38, 22.4, 236.7), "floral": (121, 91, 12.6, 48.3), "streetwear": (74, 45, 8.6, 43.7),
     "polka dot": (74, 49, 13.1, 122.7), "pearls": (76, 52, 46.3, 70.9), "backless": (52, 32, 18.1, 13.1),
     "gothic": (83, 68, 41.3, 28.1)}
pts = [dict(name=t, x=math.log2(b / a), y=math.log2(d / c)) for t, (a, b, c, d) in T.items()]
svg, g = chart("covered more, or liked more?",
    ["across: posts about it by 10 fashion publications on X, 2026 vs 2025", "up: average likes per post, 2026 vs 2025"],
    pts, {"HH": "BREAKOUTS", "LH": "SLEPT ON", "HL": "OVEREXPOSED", "LL": "FADING"},
    ("Fewer posts in 2026", "More posts in 2026"), ("fewer likes per post in 2026", "More likes per post"),
    "Source: The Data Fashion Brief count of posts on X by 10 fashion publications, 2025 and 2026",
    xticks=[(-1, "half as many"), (0, "same"), (1, "twice as many")],
    yticks=[(-2, "a quarter"), (-1, "half"), (0, "same"), (1, "2 times"), (2, "4 times"), (3, "8 times")],
    overrides={"suede": (0, -14, "middle"), "gothic": (0, 26, "middle"), "trench coat": (12, 6, "start"), "backless": (-12, 6, "end")})
write("02-trend-coverage-map", svg); print({k: v for k, v in g.items()})
