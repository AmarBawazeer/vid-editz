"""Reel 0569 face circle: while a B-roll covers the frame, his live face stays on screen in a gold-ringed disc (lower left).
One alpha ProRes 4444 clip per B-roll (renders/circle_<broll>_vN.mov), cut from the RAW 4K source so it sits UNDER the Grade
track and takes any regrade like the rest. The disc follows his face (work/face.json). Where a jump cut falls under the B-roll,
the two pieces cross-dissolve inside the disc over 6 frames (no visible jump). Design: disc scales .86 -> 1 and fades in
(.5 s), 4 px gold ring draws clockwise (.65 s), thin outer hairline, soft drop shadow, exit .3 s.
usage: python -X utf8 videos/0569/work/make_circle.py [b1_goldfire ...]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); VER = 3
sys.path.insert(0, HERE)
import make_broll as MB
SRC = os.path.join(HERE, "IMG_0569_cfr30_v2.mov")
SW, SH, W, H, SS = 1080, 1920, 1080, 1920, 2
P = json.load(open(os.path.join(HERE, "plan.json")))["pieces"]; F = json.load(open(os.path.join(HERE, "face.json")))
CX, CY, D = 222, 1170, 330            # disc centre and diameter on the 1080x1920 frame (clear of the Reels UI and of the pop-up band)
FACE = 0.40                           # face-box width as a share of the disc
GOLD = (244, 196, 48); PAD = 3        # the circle starts PAD frames after its B-roll and ends PAD frames before it
XF = 3                                # half-length of the in-disc dissolve over a jump cut
e3o = lambda u: 1 - (1 - u) ** 3; e2io = lambda u: 2 * u * u if u < .5 else 1 - (-2 * u + 2) ** 2 / 2; e2o = lambda u: 1 - (1 - u) ** 2
cl = lambda u: max(0.0, min(1.0, u))
_cache = {}


def src_frame(f):
    if f not in _cache:
        if len(_cache) > 12: _cache.clear()
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f / 30:.4f}", "-i", SRC, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True, check=True).stdout
        _cache[f] = Image.frombytes("RGB", (SW, SH), raw)
    return _cache[f]


def disc(f):
    """the square around his face for source frame f, at disc size (supersampled)"""
    side = F["w"][f] / FACE * SW; x = F["x"][f] * SW; y = F["y"][f] * SH - 0.04 * side
    return src_frame(f).resize((D * SS, D * SS), Image.LANCZOS, box=(x - side / 2, y - side / 2, x + side / 2, y + side / 2))


def face_at(r):
    """disc picture for record frame r; pieces cross-dissolve around a cut"""
    for k, q in enumerate(P):
        n = q["src_out"] - q["src_in"]
        if q["rec"] <= r < q["rec"] + n:
            cur = disc(q["src_in"] + r - q["rec"])
            if k + 1 < len(P) and r >= q["rec"] + n - XF:                 # last XF frames: next piece's pre-roll fades in
                nx = P[k + 1]; w = (r - (q["rec"] + n - XF) + .5) / (2 * XF)
                return Image.blend(cur, disc(nx["src_in"] + r - nx["rec"]), w)
            if k and r < q["rec"] + XF:                                   # first XF frames: previous piece's tail fades out
                pv = P[k - 1]; w = (r - q["rec"] + XF + .5) / (2 * XF)
                return Image.blend(disc(pv["src_out"] + r - q["rec"]), cur, w)
            return cur


def frame(r, a, b):
    t, T = (r - a) / 30, (b - a) / 30
    u_in = e3o(cl(t / .5)); u_out = e2o(cl((t - (T - .3)) / .3))
    scale = (0.86 + .14 * u_in) * (1 - .06 * u_out); op = u_in * (1 - u_out)
    M = 120 * SS; S = D * SS + 2 * M
    lay = Image.new("RGBA", (S, S))
    sh = Image.new("L", (S, S)); ImageDraw.Draw(sh).ellipse((M, M + 12 * SS, M + D * SS, M + D * SS + 12 * SS), fill=150)
    lay.putalpha(sh.filter(ImageFilter.GaussianBlur(22 * SS)))
    mask = Image.new("L", (D * SS, D * SS)); ImageDraw.Draw(mask).ellipse((0, 0, D * SS - 1, D * SS - 1), fill=255)
    pic = face_at(r).convert("RGBA"); pic.putalpha(mask); lay.paste(pic, (M, M), pic)
    dr = ImageDraw.Draw(lay); c = S / 2
    r1 = (D / 2 + 7) * SS; prog = e2io(cl((t - .08) / .65))
    if prog > 0:
        dr.arc((c - r1, c - r1, c + r1, c + r1), -90, -90 + 360 * prog, fill=GOLD + (255,), width=4 * SS)
    o2 = .55 * e2o(cl((t - .3) / .7)); r2 = (D / 2 + 26) * SS * (.94 + .06 * e2o(cl((t - .3) / .7)))
    if o2 > 0:
        ring = Image.new("RGBA", (S, S)); ImageDraw.Draw(ring).ellipse((c - r2, c - r2, c + r2, c + r2), outline=GOLD + (int(255 * o2),), width=3)
        lay = Image.alpha_composite(lay, ring)
    sz = max(2, round(S / SS * scale)); lay = lay.resize((sz, sz), Image.LANCZOS)
    if op < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * op)))
    canvas = Image.new("RGBA", (W, H)); canvas.paste(lay, (round(CX - sz / 2), round(CY - sz / 2)), lay)
    return canvas


if __name__ == "__main__":
    for c in [(n, 0, 0, a, b) for n, a, b in MB.CIRCLES if len(sys.argv) < 2 or n in sys.argv[1:]]:
        a, b = c[3] + PAD, c[4] - PAD
        out = os.path.join(RN, f"circle_{c[0]}_v{VER}.mov")
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                                "-c:v", "prores_ks", "-profile:v", "4", "-pix_fmt", "yuva444p10le", out], stdin=subprocess.PIPE)
        for r in range(a, b):
            enc.stdin.write(frame(r, a, b).tobytes())
        enc.stdin.close(); enc.wait(); print("wrote", out, b - a, "frames, record", a, flush=True)
