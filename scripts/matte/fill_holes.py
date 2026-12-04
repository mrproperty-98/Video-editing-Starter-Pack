"""Make the inside of an ISNet matte solid (fills see-through patches on a dark/printed hat), keep soft edges.
usage: fill_holes.py matte.mp4 out.mp4   (gray 1080x1080 in and out)
"""
import subprocess, sys, numpy as np
from scipy import ndimage
src, dst = sys.argv[1:3]; W = 1080
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{W}", "-r", "30", "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
n = 0
while True:
    b = rd.stdout.read(W * W)
    if len(b) < W * W: break
    a = np.frombuffer(b, np.uint8).reshape(W, W).astype(np.float32)
    m = ndimage.binary_fill_holes(a > 70)
    core = ndimage.binary_erosion(m, iterations=7)
    core = ndimage.gaussian_filter(core.astype(np.float32), 3) * 255
    out = np.maximum(a, core)
    wr.stdin.write(out.clip(0, 255).astype(np.uint8).tobytes()); n += 1
wr.stdin.close(); wr.wait(); print("filled", n)
