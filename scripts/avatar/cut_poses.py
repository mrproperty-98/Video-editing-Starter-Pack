"""Cut a sticker sheet into transparent PNG poses (900x900, bottom-aligned).
Usage: cut_poses.py SHEET OUTDIR [name1,name2,...]  (names in row-major order;
default = the 8 names of sticker-sheet.png).
Background = near-white connected to the sheet border. Large foreground components are
bodies (ordered row-major); small ones (?, bulb, !!, hearts) join the nearest body bbox.
Large enclosed pure-white holes (e.g. gap between hand and face) are also cleared."""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

src, outdir = sys.argv[1], sys.argv[2]
img = Image.open(src).convert("RGB")
a = np.asarray(img).astype(np.int16)
H, W, _ = a.shape
names = sys.argv[3].split(",") if len(sys.argv) > 3 else ["thumbs", "think", "idea", "sad", "angry", "shock", "cool", "love"]

white = (a.min(axis=2) > 228) & ((a.max(axis=2) - a.min(axis=2)) < 20)
lab, n = ndimage.label(white)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(border))
# enclosed big pure-white holes
pure = a.min(axis=2) > 244
plab, pn = ndimage.label(pure & ~bg)
psz = ndimage.sum(pure & ~bg, plab, range(1, pn + 1))
for i, s in enumerate(psz, 1):
    if s > 2500:
        bg |= plab == i
fg = ~bg
flab, fn = ndimage.label(fg)
sizes = ndimage.sum(fg, flab, range(1, fn + 1))
objs = ndimage.find_objects(flab)
bodies = [i + 1 for i, s in enumerate(sizes) if s > 0.02 * fg.size]
assert len(bodies) == len(names), (len(bodies), len(names))
def ctr(i):
    sl = objs[i - 1]
    return ((sl[0].start + sl[0].stop) / 2, (sl[1].start + sl[1].stop) / 2)
bodies.sort(key=lambda i: (int(ctr(i)[0] // (H / 2)), ctr(i)[1]))
groups = {b: [b] for b in bodies}
for i, s in enumerate(sizes, 1):
    if i in groups or s < 60:
        continue
    cy, cx = ctr(i)
    best, bd = None, 1e9
    for b in bodies:
        sl = objs[b - 1]
        dy = max(sl[0].start - cy, 0, cy - sl[0].stop)
        dx = max(sl[1].start - cx, 0, cx - sl[1].stop)
        d = (dx * dx + dy * dy) ** 0.5
        if d < bd:
            best, bd = b, d
    if bd < 120:
        groups[best].append(i)

for k, b in enumerate(bodies):
    m = np.isin(flab, groups[b])
    alpha = Image.fromarray((m * 255).astype(np.uint8))
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
    rgba = img.convert("RGBA")
    rgba.putalpha(alpha)
    rgba = rgba.crop(Image.fromarray((m * 255).astype(np.uint8)).getbbox())
    cw = max(rgba.width, rgba.height) + 24
    canvas = Image.new("RGBA", (cw, cw), (0, 0, 0, 0))
    canvas.paste(rgba, ((cw - rgba.width) // 2, cw - rgba.height - 6), rgba)
    canvas.resize((900, 900), Image.LANCZOS).save(f"{outdir}/{names[k]}.png")
print("done")
