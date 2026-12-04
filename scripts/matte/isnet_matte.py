"""ISNet subject matte for a 1080x1920 talking-head video (style "Break Phone").

The model sees the WHOLE frame (squeezed to 1024x1024; a top-only crop gave a see-through hat), every
STEP-th frame is matted and the frames between are blended. Only the top 1080 rows are written (that is
all the break-out copy needs). Output: gray 1080x1080 mp4, same frame count as the input.

  python3 -I scripts/matte/isnet_matte.py ~/.cache/isnet/isnet-general-use.onnx screen.mp4 tools/matte.mp4 3
  python3 -I scripts/matte/fill_holes.py tools/matte.mp4 tools/matte_f.mp4     # then make the hat solid

Model: scripts/matte/get-isnet.sh (rembg release, ~170 MB, not in git). CPU: ~4.5 s per matted frame.
"""
import sys, subprocess, numpy as np, onnxruntime as ort
from PIL import Image

model, src, dst = sys.argv[1:4]
STEP = int(sys.argv[4]) if len(sys.argv) > 4 else 2
W = 1080
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo",
                       "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{W}", "-r", "30",
                       "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p", dst],
                      stdin=subprocess.PIPE)
sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
iname = sess.get_inputs()[0].name


def matte(fr):
    im = np.array(Image.fromarray(fr).resize((1024, 1024), Image.BILINEAR)).astype(np.float32) / 255.0 - 0.5
    o = sess.run(None, {iname: im.transpose(2, 0, 1)[None]})[0][0, 0]
    o = (o - o.min()) / (o.max() - o.min() + 1e-6)
    return np.array(Image.fromarray((o * 255).astype(np.uint8)).resize((W, 1920), Image.BILINEAR)).astype(np.float32)[:W]


def read():
    b = rd.stdout.read(W * 1920 * 3)
    return None if len(b) < W * 1920 * 3 else np.frombuffer(b, np.uint8).reshape(1920, W, 3)


i = 0
f0 = read()
prev = matte(f0)
wr.stdin.write(prev.astype(np.uint8).tobytes())
while True:
    buf = []
    for _ in range(STEP):
        f = read()
        if f is None:
            break
        buf.append(f)
    if not buf:
        break
    nxt = matte(buf[-1])
    k = len(buf)
    for j in range(1, k):
        w = j / k
        wr.stdin.write((prev * (1 - w) + nxt * w).clip(0, 255).astype(np.uint8).tobytes())
    wr.stdin.write(nxt.astype(np.uint8).tobytes())
    prev = nxt
    i += k
    if i % 60 < STEP:
        print("frame", i, flush=True)
wr.stdin.close(); wr.wait(); print("done", i)
