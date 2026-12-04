"""Prepare the voiceover for a "camera movement" style video.

Run from the project folder:
    python3 ../../../scripts/avatar/prep_audio.py assets/audio/vo.mp3

Writes:
  assets/audio/vo-norm.wav  voice normalised to about -14.5 LUFS (48 kHz)
  tools/env.json            voice loudness per frame (30 fps, 0..1) that drives the avatar's talking bob
  tools/anton.ttf           TTF copy of Anton, used by build.py to fit caption sizes
Needs ffmpeg, numpy, fontTools + brotli (pip install --break-system-packages brotli).
"""
import json, os, subprocess, sys
import numpy as np

src = sys.argv[1]
os.makedirs("tools", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", "loudnorm=I=-14.5:TP=-1.5:LRA=11",
                "-ar", "48000", "assets/audio/vo-norm.wav"], check=True)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "assets/audio/vo-norm.wav", "-ac", "1", "-ar", "48000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.float32)
hop = 48000 // 30
n = len(x) // hop
rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
env = np.clip((20 * np.log10(rms + 1e-6) + 45) / 30, 0, 1)
out, v = [], 0.0
for e in env:  # quick attack, slower release
    v = v + (e - v) * (0.6 if e > v else 0.25)
    out.append(round(float(v), 3))
json.dump(out, open("tools/env.json", "w"))

from fontTools.ttLib import TTFont
here = os.path.dirname(os.path.abspath(__file__))
f = TTFont(os.path.join(here, "..", "..", "fonts", "anton-latin-400-normal.woff2"))
f.flavor = None
f.save("tools/anton.ttf")
print(f"voice length {len(x) / 48000:.2f}s -> set DUR in tools/build.py; env frames {n}")
