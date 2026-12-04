"""ISNet cut-out of ONE avatar still (any background) -> transparent PNG cropped to the figure.
Model: bash scripts/matte/get-isnet.sh (once).
usage: python3 -I scripts/avatar/cutout.py <model.onnx> <in.png> <out.png> [x0 x1]   (optional horizontal crop)"""
import sys, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
model, src, dst = sys.argv[1:4]
im = Image.open(src).convert("RGB")
if len(sys.argv) > 5:
    x0, x1 = int(sys.argv[4]), int(sys.argv[5]); im = im.crop((x0, 0, x1, im.height))
sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
a = np.array(im.resize((1024, 1024), Image.BILINEAR)).astype(np.float32) / 255.0 - 0.5
o = sess.run(None, {sess.get_inputs()[0].name: a.transpose(2, 0, 1)[None]})[0][0, 0]
o = (o - o.min()) / (o.max() - o.min() + 1e-6)
m = Image.fromarray((o * 255).astype(np.uint8)).resize(im.size, Image.BILINEAR)
m = Image.fromarray((np.clip((np.array(m).astype(np.float32) - 20) * 1.15, 0, 255)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
out = im.convert("RGBA"); out.putalpha(m)
bb = m.point(lambda v: 255 if v > 40 else 0).getbbox()
out.crop(bb).save(dst); print(dst, bb, im.size)
