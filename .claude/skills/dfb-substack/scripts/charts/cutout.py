"""Cut a product photo out of its plain (white or light grey) background for the bubble chart.

Usage: python3 -I cutout.py <in_image> <out.png> [tolerance, default 28]
Flood-fills the background from every edge pixel within `tolerance` of the corner colour,
keeps the largest shape, softens the edge by 1px and crops tight. Fine for brand product shots;
for busy backgrounds use runway-colour-combos/scripts/cutout.py (rembg) instead.
"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]; tol = int(sys.argv[3]) if len(sys.argv) > 3 else 28
im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(int)
h, w, _ = a.shape
corners = np.array([a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]]); bg = np.median(corners, axis=0)
near = np.abs(a - bg).max(axis=2) <= tol
lab, n = ndimage.label(near)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
background = np.isin(lab, list(edge))
fg = ~background
lab2, n2 = ndimage.label(fg)
if n2:
    sizes = ndimage.sum(fg, lab2, range(1, n2 + 1)); fg = lab2 == (np.argmax(sizes) + 1)
fg = ndimage.binary_fill_holes(fg)
alpha = Image.fromarray((fg * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
rgba = im.copy(); rgba.putalpha(alpha)
ys, xs = np.where(fg); rgba.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)).save(out)
print("wrote", out)
