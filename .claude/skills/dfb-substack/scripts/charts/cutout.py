"""Cut a product photo out of its plain (white or light grey) background for the bubble chart.

Usage: python3 -I cutout.py <in_image> <out.png> [tolerance, default 28] [crop right px, default 0]
Flood-fills the background from every edge pixel within `tolerance` of the corner colour,
also clears enclosed background patches (seen through handles or openings)
bigger than 0.3% of the image, keeps the largest shape, softens the edge by 1px and crops tight. Fine for brand product shots;
for busy backgrounds use runway-colour-combos/scripts/cutout.py (rembg) instead.
"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]; tol = int(sys.argv[3]) if len(sys.argv) > 3 else 28
cut = int(sys.argv[4]) if len(sys.argv) > 4 else 0
im = Image.open(src).convert("RGB"); im = im.crop((0, 0, im.width - cut, im.height)); a = np.asarray(im).astype(int)
h, w, _ = a.shape
corners = np.array([a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]]); bg = np.median(corners, axis=0)
near = np.abs(a - bg).max(axis=2) <= tol
lab, n = ndimage.label(near)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
sizes_bg = ndimage.sum(near, lab, range(1, n + 1))
big = {i + 1 for i, z in enumerate(sizes_bg) if z > 0.003 * h * w}
background = np.isin(lab, list(edge | big))
fg = ~background
lab2, n2 = ndimage.label(fg)
if n2:
    sizes = ndimage.sum(fg, lab2, range(1, n2 + 1)); fg = lab2 == (np.argmax(sizes) + 1)
fg = fg | (ndimage.binary_fill_holes(fg) & ~background)
fg = ndimage.binary_erosion(fg, iterations=2)  # drop the light halo left by the photo's background
cols = fg.sum(axis=0); fg[:, cols < 0.02 * fg.shape[0]] = False  # drop thin edge slivers from neighbouring photos
alpha = Image.fromarray((fg * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
rgba = im.copy(); rgba.putalpha(alpha)
ys, xs = np.where(fg); rgba.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)).save(out)
print("wrote", out)
