"""Reel 0554 bottom vignette v2 (user, 2026-11-14: "only on the main reel, not on B-rolls and stuff, and a little less intense").
Same picture as before (work/vig_frame.png, bottom half only) at K = 0.87 of its strength, and its opacity follows the B-roll:
it fades out over each B-roll's 8-frame dissolve-in, is fully off while the B-roll (and its face circle) is up, and fades back
with the dissolve-out. One clip for the whole reel, same track. usage: python -X utf8 videos/0554/work/make_vignette.py"""
import os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import make_broll as MB
K, END, VER = 0.87, 1407, 2
im = np.asarray(Image.open(os.path.join(HERE, "vig_frame.png")).convert("RGBA")).copy()
A = im[..., 3].astype(np.float32)


def broll_alpha(r):
    a = 0.0
    for c in MB.clips:
        rin, rout, D = c[3], c[4], MB.D
        if rin <= r < rout:
            a = max(a, min(1.0, (r - rin + 1) / D, (rout - r) / D))
    return a


out = os.path.join(HERE, "..", "renders", f"bottom_vignette_1407f_v{VER}.mov")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-r", "30", "-i", "-",
                        "-c:v", "prores_ks", "-profile:v", "4", "-pix_fmt", "yuva444p10le", out], stdin=subprocess.PIPE)
cache = {}
for r in range(END):
    k = round(K * (1 - broll_alpha(r)), 4)
    if k not in cache:
        f = im.copy(); f[..., 3] = np.clip(A * k, 0, 255).astype(np.uint8); cache[k] = f.tobytes()
    enc.stdin.write(cache[k])
enc.stdin.close(); enc.wait()
print("wrote", out, "strength", K, "off during", [(c[3], c[4]) for c in MB.clips])
