"""Reel 0540 cinematic camera layer: one 1080x1920 ProRes 422 HQ clip per kept piece, cut from the 4K CFR source, with a slow
dolly push (z0 -> z1 over the piece, about the face) and crash-zooms through the uncovered jump cuts (the cut sits on the
fastest, most blurred frame: 5 f accelerating in, 6 f decelerating out). Sits on the "Camera" track right above V1, under
B-roll and under the Grade track. V1 keeps the plain pieces. usage: python -X utf8 videos/0540/work/make_camera.py [A B ...]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "renders", "cam"); VER = 2
SRC = os.path.join(HERE, "IMG_0540_cfr30_v1.mov")
SW, SH, W, H = 2160, 3840, 1080, 1920
CX, CY = 0.50, 0.36                   # zoom centre = his face
PRE, POST, PEAK, BLUR = 5, 6, 1.20, 0.10
P = json.load(open(os.path.join(HERE, "plan.json")))["pieces"]
ZCUTS = {"P02": "out", "P03": "in", "P08": "out", "P09": "in", "P11": "out", "P12": "in"}   # crash zooms through cuts 213, 790, 979; every other cut is a hard punch change or under B-roll


def crop(im, z):
    w, h = SW / z, SH / z
    x0 = min(max(SW * CX - w / 2, 0), SW - w); y0 = min(max(SH * CY - h / 2, 0), SH - h)
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)), np.float32)


def frame(im, z, blur, taps=9):
    if blur < 0.002:
        return crop(im, z)
    return sum(crop(im, z * (1 + blur * k / (taps - 1))) for k in range(taps)) / taps


def main():
    os.makedirs(OUT, exist_ok=True)
    for q in [q for q in P if len(sys.argv) < 2 or q["name"] in sys.argv[1:]]:
        n = q["src_out"] - q["src_in"]; mode = ZCUTS.get(q["name"], "")
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{q['src_in'] / 30:.4f}", "-i", SRC, "-frames:v", str(n), "-f", "rawvideo",
                               "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        name = os.path.join(OUT, f"cam_{q['name']}_v{VER}.mov")
        wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                               "-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt", "yuv422p10le", "-color_primaries", "bt709", "-color_trc", "bt709",
                               "-colorspace", "bt709", name], stdin=subprocess.PIPE)
        for i in range(n):
            im = Image.frombytes("RGB", (SW, SH), rd.stdout.read(SW * SH * 3))
            u = i / (n - 1)
            z = q["z0"] + (q["z1"] - q["z0"]) * (u * u * (3 - 2 * u) * 0.5 + u * 0.5)      # mostly linear dolly, softly eased ends
            blur = 0.0
            if mode in ("out", "both") and i >= n - PRE:
                e = ((i - (n - PRE) + 1) / PRE) ** 2.4
                z *= 1 + (PEAK - 1) * e; blur = BLUR * e
            if mode in ("in", "both") and i < POST:
                e = 1 - (1 - i / (POST - 1)) ** 2.6
                z *= PEAK + (1 - PEAK) * e; blur = BLUR * (1 - e) ** 1.6
            wr.stdin.write(np.clip(frame(im, z, blur), 0, 255).astype(np.uint8).tobytes())
        wr.stdin.close(); wr.wait(); rd.wait()
        print("wrote", name, n, "frames", q["z0"], "->", q["z1"], mode, flush=True)


main()
