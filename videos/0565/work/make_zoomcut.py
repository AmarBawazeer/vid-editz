"""Reel 0565 camera moves, v2 (user, 2026-11-15: "the zoom looks random, he is just popping in and out. Zoom in before a clip, then
zoom out after that; don't zoom in and out on the same thing").
Every uncovered cut now carries ONE move in ONE direction: at a cut the picture pushes in (1.0 -> PUNCH, the move runs through the
cut: 5 frames accelerating before it, 6 decelerating after), the next piece plays at PUNCH, and at the following cut it pulls
back out to 1.0. Never in-and-out on the same shot. Wide (1.0, native framing) and close (PUNCH) pieces alternate; a state may
change unseen under an opaque B-roll. The zoom is centred on his face (work/face.json), so he stays put.
One 1080x1920 ProRes 422 HQ clip per CLOSE stretch, including its move in and its move out -> renders/zoom/punch_<start>_vN.mov,
placed on the "Cut FX" track at start - 5. The Footage track under it is untouched.
  --base  also writes work/base_v1.mp4: the whole cut flattened with these moves (a WORK file for cutouts, the backdrop and previews).
usage: python -X utf8 videos/0565/work/make_zoomcut.py [--base]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "renders", "zoom"); SRC = os.path.join(HERE, "IMG_0565_cfr30_v2.mov")
SW, SH, W, H = 1080, 1920, 1080, 1920
PRE, POST, PUNCH, BLUR = 5, 6, 1.15, 0.06
PLAN = json.load(open(os.path.join(HERE, "plan.json"))); P = PLAN["pieces"]
F = json.load(open(os.path.join(HERE, "face.json")))
VER = 1
# close stretches (record frames): start cut, end cut, is the end visible? (False = it ends unseen under an opaque B-roll: a plain switch)
CLOSE = [(117, 248, True), (271, 308, True), (355, 435, True), (466, 508, True), (711, 787, True), (1176, 1276, True), (1315, 1353, True)]
ZCUTS = [117, 248, 271, 308, 355, 435, 466, 508, 711, 787, 1176, 1276, 1315, 1353]


def ramp(r, c):
    """progress 0..1 of a move through cut c at record frame r, and its speed (for the blur)"""
    if r < c - PRE: return 0.0, 0.0
    if r >= c + POST: return 1.0, 0.0
    if r < c:
        e = ((r - (c - PRE) + 1) / PRE) ** 2.2; return 0.46 * e, e
    e = 1 - (1 - (r - c + 1) / POST) ** 2.4; return 0.46 + 0.54 * e, (1 - e) ** 1.4


def zoom_at(r):
    """(zoom, blur) at record frame r"""
    for a, b, vis in CLOSE:
        if a - PRE <= r < a + POST:
            u, v = ramp(r, a); return 1 + (PUNCH - 1) * u, BLUR * v
        if vis and b - PRE <= r < b + POST:
            u, v = ramp(r, b); return PUNCH + (1 - PUNCH) * u, BLUR * v
        if a <= r < b:
            return PUNCH, 0.0
    return 1.0, 0.0


def src_of(r):
    for q in P:
        if q["rec"] <= r < q["rec"] + q["src_out"] - q["src_in"]:
            return q["src_in"] + r - q["rec"]


def crop(im, f, z):
    w = 1 / z; x0 = F["x"][f] * (1 - w); y0 = F["y"][f] * (1 - w)          # zoom about his face: it does not move
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0 * SW, y0 * SH, (x0 + w) * SW, (y0 + w) * SH)), np.float32)


def frame(im, f, z, blur, taps=9):
    if blur < 0.002:
        return crop(im, f, z)
    return sum(crop(im, f, z * (1 + blur * k / (taps - 1))) for k in range(taps)) / taps


def reader(f, n):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{f / 30:.4f}", "-i", SRC, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)


def writer(name):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                             "-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt", "yuv422p10le", "-color_primaries", "bt709", "-color_trc", "bt709",
                             "-colorspace", "bt709", name], stdin=subprocess.PIPE)


def run(r0, r1, wr):
    """render record frames [r0, r1) into the writer"""
    r = r0
    while r < r1:
        q = next(q for q in P if q["rec"] <= r < q["rec"] + q["src_out"] - q["src_in"])
        e = min(r1, q["rec"] + q["src_out"] - q["src_in"]); rd = reader(src_of(r), e - r)
        for rr in range(r, e):
            im = Image.frombytes("RGB", (SW, SH), rd.stdout.read(SW * SH * 3)); z, b = zoom_at(rr)
            wr.stdin.write(np.clip(frame(im, src_of(rr), z, b), 0, 255).astype(np.uint8).tobytes())
        rd.wait(); r = e


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if "--base" in sys.argv:
        wr = writer(os.path.join(HERE, "base_v1.mp4")); run(0, PLAN["end"], wr); wr.stdin.close(); wr.wait(); print("wrote base_v1.mp4", PLAN["end"])
    else:
        for a, b, vis in CLOSE:
            name = os.path.join(OUT, f"punch_{a}_v{VER}.mov"); wr = writer(name); run(a - PRE, b + (POST if vis else 0), wr); wr.stdin.close(); wr.wait()
            print("wrote", name, b + (POST if vis else 0) - (a - PRE), "frames", flush=True)
