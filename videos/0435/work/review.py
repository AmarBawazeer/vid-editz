"""Composite snapshot PNGs over the frame they will sit on (footage with punch-in, B-roll, cutout, logo) for review.
usage: review.py <out.png> <layer_dir>:<t>[,<t>...] ...  -> one row of 360x640 tiles"""
import os, subprocess, sys, glob
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as P
W = os.path.join(P.REEL, "work"); LOGO = os.path.join(W, "logo", "felix_only_shadow.png")


def grab(src, n, alpha=False):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
    return Image.frombytes("RGBA", (1080, 1920), raw[:1080 * 1920 * 4])


def zoomed(im, z):
    if z == 1: return im
    w, h = round(1080 * z), round(1920 * z)
    return im.resize((w, h), Image.BICUBIC).crop(((w - 1080) // 2, (h - 1920) // 2, (w - 1080) // 2 + 1080, (h - 1920) // 2 + 1920))


def background(f, cutout=True):
    im = zoomed(grab(os.path.join(W, os.environ.get("REV_BG", "graded.mov")), f), P.zoom_at(f))
    if cutout:
        for a, b, z in P.CUTOUT:
            if a <= f < b:
                im = Image.alpha_composite(im, zoomed(grab(os.path.join(P.REEL, "renders", "cutout_v1.mov"), f), z))
    for c in sorted(P.BROLL, key=lambda c: c["track"]):
        if c["rin"] <= f < c["rout"]:
            im = Image.alpha_composite(im, grab(c["file"], f - c["rin"]))
    return im


def tile(layer, t):
    f = round(t * 30)
    hits = glob.glob(os.path.join(W, "snap", layer, f"frame-*-at-{t:g}s.png"))
    under = background(f, cutout=False) if layer == "behind" else background(f)
    if layer == "behind":     # behind layer goes UNDER the cutout
        under = Image.alpha_composite(under, Image.open(hits[0]).convert("RGBA"))
        for a, b, z in P.CUTOUT:
            if a <= f < b:
                under = Image.alpha_composite(under, zoomed(grab(os.path.join(P.REEL, "renders", "cutout_v1.mov"), f), z))
    elif hits:
        under = Image.alpha_composite(under, Image.open(hits[0]).convert("RGBA"))
    under = Image.alpha_composite(under, Image.open(LOGO).convert("RGBA"))
    return under.convert("RGB").resize((360, 640), Image.LANCZOS)


tiles = []
for spec in sys.argv[2:]:
    layer, ts = spec.split(":")
    tiles += [tile(layer, float(t)) for t in ts.split(",")]
sheet = Image.new("RGB", (360 * len(tiles), 640))
for i, t in enumerate(tiles):
    sheet.paste(t, (360 * i, 0))
sheet.save(sys.argv[1]); print("wrote", sys.argv[1])
