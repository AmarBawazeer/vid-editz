"""Reel 0569: clean the presenter cutouts. On motion-blurred frames (inside a zoom move) the background remover can grab a strip of
the desk or leave a hole, which shows as a bright "spot left out" of the dimmed backdrop for one frame (user, 2026-11-15).
Rule: a frame's matte may not reach further than the mattes 3 frames before and after it, grown by GROW px (hands move, desks
do not jump), and small holes are closed. Reads renders/cutout_<k>_v2.mov, writes renders/cutout_<k>_v3.mov, prints what changed.
usage: python -X utf8 videos/0569/work/clean_cutout.py hook goals"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders")
W, H, GROW, NB, CLOSE = 1080, 1920, 61, 3, 21
for k in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(RN, f"cutout_{k}_v2.mov"), "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                         capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 4).copy(); n = len(fr)
    A = [Image.fromarray(f[..., 3]) for f in fr]
    out = os.path.join(RN, f"cutout_{k}_v3.mov")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", out], stdin=subprocess.PIPE)
    for i in range(n):
        nb = [A[j] for j in (i - NB, i + NB) if 0 <= j < n]
        allow = nb[0] if len(nb) == 1 else Image.fromarray(np.maximum(np.asarray(nb[0]), np.asarray(nb[1])))
        allow = allow.filter(ImageFilter.MaxFilter(GROW)).filter(ImageFilter.GaussianBlur(6))
        a = A[i].filter(ImageFilter.MaxFilter(CLOSE)).filter(ImageFilter.MinFilter(CLOSE))            # close small holes
        a = np.maximum(np.asarray(a), np.asarray(A[i]))
        new = np.minimum(a, np.asarray(allow))
        cut = int(((np.asarray(A[i]) > 128) & (new <= 128)).sum()); add = int(((np.asarray(A[i]) <= 128) & (new > 128)).sum())
        if cut > 400 or add > 400: print(f"{k} frame {i}: removed {cut} px, filled {add} px")
        f = fr[i].copy(); f[..., 3] = new; enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait(); print("wrote", out, n, "frames", flush=True)
