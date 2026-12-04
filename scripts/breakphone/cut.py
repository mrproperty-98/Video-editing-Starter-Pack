"""Cut your raw talking-head take (remove head/tail and long pauses) and build the frame-break layers.
Copy this file into your project as tools/cut.py, then fill SEGS (source seconds to KEEP) from silencedetect.

  python3 tools/cut.py cut  RAW.mp4            -> assets/media/screen.mp4 (1080x1920 CFR 30) + assets/audio/vo.wav
  python3 -I ../../../scripts/matte/isnet_matte.py ~/.cache/isnet/isnet-general-use.onnx assets/media/screen.mp4 tools/matte.mp4 3
  python3 -I ../../../scripts/matte/fill_holes.py tools/matte.mp4 tools/matte_f.mp4 && mv tools/matte_f.mp4 tools/matte.mp4
  python3 tools/cut.py fg                      -> assets/media/fg.webm (top 1080x1080, VP9 + alpha) for the break-out copy
"""
import json, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SEGS = [(round(round(a * 30) / 30, 4), round(round(b * 30) / 30, 4)) for a, b in
        [(0.0, 5.0)]]   # EXAMPLE ONLY: replace with your own (start, end) pairs
run = lambda c: subprocess.run(["ffmpeg", "-v", "error", "-y"] + c, check=True)


def cut(raw):
    json.dump(SEGS, open(ROOT / "tools/segs.json", "w"))
    (ROOT / "assets/media").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/audio").mkdir(parents=True, exist_ok=True)
    expr = "+".join(f"between(t,{a - 0.005},{b - 0.02})" for a, b in SEGS)
    run(["-i", raw, "-vf", f"fps=30,select='{expr}',setpts=N/30/TB,scale=1080:1920,format=yuv420p", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-g", "30", str(ROOT / "assets/media/screen.mp4")])
    fau = [f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.015:.3f}:d=0.015[a{i}]"
           for i, (a, b) in enumerate(SEGS)]
    g = ";".join(fau) + ";" + "".join(f"[a{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=0:a=1[aa]"
    run(["-i", raw, "-filter_complex", g, "-map", "[aa]", "-ar", "48000", "-ac", "1", str(ROOT / "assets/audio/vo.wav")])
    print("total", sum(b - a for a, b in SEGS))


def fg():
    run(["-i", str(ROOT / "assets/media/screen.mp4"), "-i", str(ROOT / "tools/matte.mp4"), "-filter_complex",
         "[0:v]crop=1080:1080:0:0[v];[1:v]format=gray,lut=y='clip((val-40)*1.5,0,255)',drawbox=x=0:y=0:w=1080:h=400:color=black:t=fill[m];[v][m]alphamerge,format=yuva420p[o]",
         "-map", "[o]", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "26", "-deadline", "realtime",
         "-cpu-used", "8", "-row-mt", "1", "-an", str(ROOT / "assets/media/fg.webm")])


if __name__ == "__main__":
    cut(sys.argv[2]) if sys.argv[1] == "cut" else fg()
