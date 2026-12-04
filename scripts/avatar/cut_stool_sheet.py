"""Cut a white-background sheet of full-body avatar poses (e.g. sitting on a stool) into aligned transparent PNGs ("style avatar").

usage: python3 scripts/avatar/cut_stool_sheet.py <sheet.png> <out_dir> name1 name2 name3 ...
Names go left to right. Each pose is scaled to 1500 px tall (hair to shoe) and placed on a 1024x1536 canvas with
the head centred at x=485, hair at y≈14, so every pose (and the talking base avatar) lines up in the same box.
Small parts that float apart from the body (e.g. the idea pose's light bulb and its rays) join the nearest pose.
Edges: alpha eroded 2 px and light fringe pixels repainted (no white halo on coloured backgrounds).
"""
import sys, os
import numpy as np, cv2
from PIL import Image, ImageFilter
from scipy import ndimage

sheet, out_dir, names = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out_dir, exist_ok=True)
src = Image.open(sheet).convert("RGBA")
im = np.array(src.convert("RGB")).astype(int)

# background = near-white neutral regions touching the border, plus big enclosed white holes (between legs/stool)
cand = ((255 - im.min(axis=2)) < 24) & ((im.max(axis=2) - im.min(axis=2)) < 16)
lab, n = ndimage.label(cand)
sizes = ndimage.sum(cand, lab, range(1, n + 1))
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
big = {i + 1 for i, s in enumerate(sizes) if s > 1200}
bg = ndimage.binary_dilation(np.isin(lab, list(edge | big)), iterations=1)
fg = ~bg
comp, m = ndimage.label(fg)
csize = ndimage.sum(fg, comp, range(1, m + 1))
bodies = sorted([i + 1 for i, s in enumerate(csize) if s > 50000],
                key=lambda c: np.where(comp == c)[1].mean())
assert len(bodies) == len(names), f"found {len(bodies)} bodies, got {len(names)} names"
centres = [np.where(comp == c)[1].mean() for c in bodies]
groups = {c: [c] for c in bodies}
for i, s in enumerate(csize):
    c = i + 1
    if c in bodies or s < 30:
        continue
    ys, xs = np.where(comp == c)
    if ys.mean() > 260:          # only floating props near the top (bulbs, sparkles); skip specks lower down
        continue
    k = int(np.argmin([abs(xs.mean() - cx) for cx in centres]))
    groups[bodies[k]].append(c)

for name, body in zip(names, bodies):
    mask = np.isin(comp, groups[body])
    bm = comp == body
    ys, xs = np.where(bm)
    top, bot = ys.min(), ys.max()
    hx = np.where(bm[top:top + 110])[1].mean()          # hair centre = head x
    mask = ndimage.binary_erosion(mask, iterations=2)
    a = Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.0))
    pose = src.copy(); pose.putalpha(a)
    sc = 1500 / (bot - top)
    pose = pose.resize((int(src.width * sc), int(src.height * sc)), Image.LANCZOS)
    canvas = Image.new("RGBA", (1024, 1536), (0, 0, 0, 0))
    canvas.paste(pose, (int(485 - hx * sc), int(14 - top * sc)), pose)
    # repaint light neutral fringe pixels on the outer band
    arr = cv2.cvtColor(np.array(canvas), cv2.COLOR_RGBA2BGRA)
    al = arr[..., 3] > 20
    band = al & ~ndimage.binary_erosion(al, iterations=4)
    rgb = arr[..., :3]
    fix = band & (rgb.min(axis=2) > 150) & ((rgb.max(axis=2).astype(int) - rgb.min(axis=2)) < 40)
    fix = cv2.dilate(fix.astype(np.uint8) * 255, np.ones((3, 3), np.uint8))
    arr[..., :3] = cv2.inpaint(np.ascontiguousarray(rgb), fix, 5, cv2.INPAINT_TELEA)
    cv2.imwrite(os.path.join(out_dir, f"{name}.png"), arr)
    print(name, round(sc, 3), "props:", len(groups[body]) - 1)
