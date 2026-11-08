"""Zoom-through transitions that hide jump cuts (user rule 2026-11-07: the cut sits on the PEAK of the motion).
For each cut frame c (timeline frame where piece B starts) render frames c-PRE .. c+POST-1 from the graded footage:
  before the cut: zoom 1 -> Z, ease-in (accelerating), radial blur growing to max on the last frame before the cut
  after the cut:  zoom Z -> 1 (or 1/Z -> 1 for an 'out' move), ease-out (decelerating), blur fading from max
so the jump happens on the fastest, most blurred frame. Output: opaque ProRes 4444 per cut, placed above the
user's adjustment clip (graded.mov already carries the grade).
usage: python make_zoomcut.py <graded.mov> <out_dir> <cut>[:z0:z1[:peak]] ...   (frames, timeline-relative)"""
import os, subprocess, sys
import numpy as np
from PIL import Image

W, H, PRE, POST = 1080, 1920, 5, 6


def read(src, f0, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f0 / 30:.4f}", "-i", src, "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return [Image.frombytes("RGB", (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]


def zoom(im, z, cy=0.5):
    """scale about a point a bit above centre (where his head is) and crop back to W x H"""
    if abs(z - 1) < 1e-4:
        return np.asarray(im, np.float32)
    if z < 1:   # zoom-out: pad by mirroring is ugly; instead treat as zooming the NEXT frame in from 1/z (handled by caller)
        z = 1.0
    w, h = round(W * z), round(H * z)
    big = im.resize((w, h), Image.BICUBIC)
    x0 = round((w - W) * 0.5); y0 = round((h - H) * cy)
    return np.asarray(big.crop((x0, y0, x0 + W, y0 + H)), np.float32)


def zblur(im, z, amount, taps=9):
    """radial zoom blur: average of copies zoomed from z to z*(1+amount)"""
    if amount < 0.002:
        return zoom(im, z)
    acc = np.zeros((H, W, 3), np.float32)
    for k in range(taps):
        acc += zoom(im, z * (1 + amount * k / (taps - 1)))
    return acc / taps


def main():
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for spec in sys.argv[3:]:
        parts = spec.split(":")
        # spec: cut[:z0:z1[:peak]]  z0/z1 = base zoom of the outgoing / incoming piece (Resolve ZoomX about the centre)
        c = int(parts[0]); z0 = float(parts[1]) if len(parts) > 1 else 1.0; z1 = float(parts[2]) if len(parts) > 2 else 1.0
        P = float(parts[3]) if len(parts) > 3 else 1.22
        fr = read(src, c - PRE, PRE + POST)
        res = []
        for i, im in enumerate(fr):
            if i < PRE:                       # outgoing: accelerate into the zoom
                u = (i + 1) / PRE                 # 0.2 .. 1.0
                e = u ** 2.4                      # ease-in
                z = z0 * (1 + (P - 1) * e)
                blur = 0.11 * e
            else:                             # incoming: decelerate out of it
                u = (i - PRE) / (POST - 1)        # 0 .. 1: last frame = exactly the next piece's scale, no blur
                e = 1 - (1 - u) ** 2.6            # ease-out
                z = z1 * (P + (1 - P) * e)
                blur = 0.11 * (1 - e) ** 1.6
            res.append(np.clip(zblur(im, z, blur), 0, 255).astype(np.uint8))
        name = os.path.join(out, f"zc_{c:04d}_v2.mov")
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                              "-i", "-", "-c:v", "prores_ks", "-profile:v", "4", "-pix_fmt", "yuva444p12le", name], stdin=subprocess.PIPE)
        for a in res:
            p.stdin.write(a.tobytes())
        p.stdin.close(); p.wait()
        print("wrote", name, "frames", c - PRE, "-", c + POST - 1, z0, z1, P)


main()
