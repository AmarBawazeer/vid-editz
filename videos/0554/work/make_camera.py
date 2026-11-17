"""Reel 0554 camera layer: one 1080x1920 ProRes 422 HQ clip per kept piece, cut from the 4K CFR source (colours untouched).
Each clip: the crop FOLLOWS his face (work/face.json, smoothed) so he stays put, a slow dolly push z0 -> z1, and crash zooms
through the uncovered wide-to-wide cuts (5 f accelerating in, 6 f decelerating out; the cut sits on the fastest, most blurred frame).
A second man sits at the right edge of the raw frame: the crop never goes right of XMAX, so he is framed out.
Sits on the "Camera" track above V1, under B-roll and under the Grade (Adjustment Clip) track.
usage: python -X utf8 videos/0554/work/make_camera.py [P01 P02 ...] [--sheet]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "renders", "cam"); VER = 1
SRC = os.path.join(HERE, "IMG_0554_cfr30_v1.mov")
SW, SH, W, H = 2160, 3840, 1080, 1920
AX, AY = 0.50, 0.50                   # where his face (YuNet box centre) sits in the output, when the frame edge allows it
PRE, POST, PEAK, BLUR = 5, 6, 1.20, 0.10
PLAN = json.load(open(os.path.join(HERE, "plan.json"))); P = PLAN["pieces"]
F = json.load(open(os.path.join(HERE, "face.json")))
ZCUTS = {"P01": "out", "P02": "in", "P05": "out", "P06": "in", "P10": "out", "P11": "in", "P12": "out", "P13": "in"}   # crash zooms through cuts 66, 542, 939, 1114
xmax = lambda f: 0.795 if f < 540 else 0.835      # right limit of the crop (fraction of the raw width): the other man starts here


def sm(v, k=31):
    v = np.asarray(v, float); pad = np.pad(v, k // 2, mode="edge"); return np.convolve(pad, np.ones(k) / k, mode="valid")


FX, FY = sm(F["x"]), sm(F["y"])


def box(f, z):
    """crop box (x0, y0, w, h) in raw-frame fractions for source frame f at zoom z"""
    w = h = 1 / z
    x0 = min(max(FX[f] - AX * w, 0), xmax(f) - w); y0 = min(max(FY[f] - AY * h, 0), 1 - h)
    return x0, y0, w, h


def zoom_at(q, i):
    """zoom and blur for frame i of piece q"""
    n = q["src_out"] - q["src_in"]; mode = ZCUTS.get(q["name"], "")
    u = i / (n - 1)
    z = q["z0"] + (q["z1"] - q["z0"]) * (u * u * (3 - 2 * u) * 0.5 + u * 0.5)
    blur = 0.0
    if mode in ("out", "both") and i >= n - PRE:
        e = ((i - (n - PRE) + 1) / PRE) ** 2.4; z *= 1 + (PEAK - 1) * e; blur = BLUR * e
    if mode in ("in", "both") and i < POST:
        e = 1 - (1 - i / (POST - 1)) ** 2.6; z *= PEAK + (1 - PEAK) * e; blur = BLUR * (1 - e) ** 1.6
    return z, blur


def crop(im, f, z):
    x0, y0, w, h = box(f, z)
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0 * SW, y0 * SH, (x0 + w) * SW, (y0 + h) * SH)), np.float32)


def frame(im, f, z, blur, taps=9):
    if blur < 0.002:
        return crop(im, f, z)
    return sum(crop(im, f, z * (1 + blur * k / (taps - 1))) for k in range(taps)) / taps


def face_out(q, i):
    """his face centre in OUTPUT pixels for frame i of piece q (for pop-up placement and checks)"""
    f = q["src_in"] + i; z, _ = zoom_at(q, i); x0, y0, w, h = box(f, z)
    return (F["x"][f] - x0) / w * W, (F["y"][f] - y0) / h * H, F["w"][f] / w * W


def main():
    os.makedirs(OUT, exist_ok=True)
    names = [a for a in sys.argv[1:] if not a.startswith("--")]
    for q in [q for q in P if not names or q["name"] in names]:
        n = q["src_out"] - q["src_in"]
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{q['src_in'] / 30:.4f}", "-i", SRC, "-frames:v", str(n), "-f", "rawvideo",
                               "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        name = os.path.join(OUT, f"cam_{q['name']}_v{VER}.mov")
        wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                               "-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt", "yuv422p10le", "-color_primaries", "bt709", "-color_trc", "bt709",
                               "-colorspace", "bt709", name], stdin=subprocess.PIPE)
        for i in range(n):
            im = Image.frombytes("RGB", (SW, SH), rd.stdout.read(SW * SH * 3))
            z, blur = zoom_at(q, i)
            wr.stdin.write(np.clip(frame(im, q["src_in"] + i, z, blur), 0, 255).astype(np.uint8).tobytes())
        wr.stdin.close(); wr.wait(); rd.wait()
        fx, fy, fw = face_out(q, n // 2)
        print("wrote", name, n, "frames", q["z0"], "->", q["z1"], ZCUTS.get(q["name"], ""), f"face mid ({fx:.0f},{fy:.0f}) w {fw:.0f}", flush=True)


if __name__ == "__main__":
    main()
