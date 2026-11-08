"""Face circle layer for reel 0435, rendered in Python (the HyperFrames render of the kit's video circle failed silently).
Same design as the pop kit + editorial ring: live graded footage cropped around the head (face.js track), disc scales
0.86->1 and fades in (0.55 s power3.out), 3 px gold ring draws clockwise from the top (0.7 s power2.inOut, +0.1 s),
1.2 px outer hairline at r+18 fades to 55 %, soft drop shadow; exit 0.35 s (fade + scale 0.94). Name tag on the first
circle (Fraunces 46 ivory + Geist 24 gold tracked caps). Output: renders/circle_vN.mov, 1080x1920 ProRes 4444, full length.
usage: circle_render.py <out.mov>"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, "scripts"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan as P
import editorial_mg as E

R = P.REEL; W, H = 1080, 1920; SS = 2; SRC = os.environ.get("CIRCLE_SRC", "graded.mov")
s = open(os.path.join(R, "face.js")).read(); F = json.loads(s[s.index("{"):s.rindex("}") + 1])
CX, CY, D, ZM = 220, 1060, 360, 0.30
GOLD, IVORY = (227, 176, 75), (251, 243, 226)
TAG = {0: ("Abid Razvi", "MANAGING DIRECTOR")}

ease3o = lambda u: 1 - (1 - u) ** 3
ease2io = lambda u: 2 * u * u if u < .5 else 1 - (-2 * u + 2) ** 2 / 2
ease2o = lambda u: 1 - (1 - u) ** 2
cl = lambda u: max(0.0, min(1.0, u))


def frames(f0, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f0 / 30:.4f}", "-i", os.path.join(R, "work", SRC), "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return [Image.frombytes("RGB", (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]


def font(kind, size):
    f = ImageFont.truetype(os.path.join(E.FONTS, E._F["serif" if kind == "h" else "sans"]), size)
    f.set_variation_by_axes([144, 640, 0, 0] if kind == "h" else [640])
    return f


def tag_layer(name, role):
    """name + role as an RGBA image (SS scale) with a soft text shadow, centred on x = 0 of its own canvas"""
    w, h = 900 * SS, 170 * SS
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    fn, fr = font("h", 56 * SS), font("lab", 28 * SS)
    d.text((w // 2, 0), name, font=fn, fill=IVORY + (255,), anchor="ma")
    # tracked caps: draw letter by letter
    tr = 0.20 * 28 * SS; tot = sum(fr.getlength(c) for c in role) + tr * (len(role) - 1); x = w / 2 - tot / 2
    for c in role:
        d.text((x, 76 * SS), c, font=fr, fill=GOLD + (255,)); x += fr.getlength(c) + tr
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for blur, k, dy in ((2, .75, 2), (8, .65, 6), (22, .5, 14)):          # layered drop shadow on the letters only
        a = im.getchannel("A").filter(ImageFilter.GaussianBlur(blur * SS)).point(lambda v, k=k: int(v * k))
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sh.putalpha(a)
        out.alpha_composite(sh, (0, dy * SS))
    out = Image.alpha_composite(out, im)
    return out


def circle_frame(src, f, a, b, idx):
    t, T = (f - a) / 30, (b - a) / 30
    fx, fy, fr = F["x"][f], F["y"][f], F["r"][f]
    k = D * ZM / fr
    # source region that lands in the disc: face at (D/2, D/2 + .06 D)
    side = D / k; x0 = fx - side / 2; y0 = fy - .06 * D / k - side / 2
    crop = src.crop((round(x0), round(y0), round(x0 + side), round(y0 + side))).resize((D * SS, D * SS), Image.BICUBIC)
    u_in = ease3o(cl(t / .55)); u_out = ease2o(cl((t - (T - .35)) / .35))
    scale = (0.86 + .14 * u_in) * (1 - .06 * u_out); op = u_in * (1 - u_out)
    M = 140 * SS; S = D * SS + 2 * M                    # local canvas with margin for ring + shadow
    lay = Image.new("RGBA", (S, S))
    mask = Image.new("L", (D * SS, D * SS)); ImageDraw.Draw(mask).ellipse((0, 0, D * SS - 1, D * SS - 1), fill=255)
    disc = crop.convert("RGBA"); disc.putalpha(mask)
    # shadow
    sh = Image.new("L", (S, S)); ImageDraw.Draw(sh).ellipse((M, M + 10 * SS, M + D * SS, M + D * SS + 10 * SS), fill=int(255 * .55))
    sh = sh.filter(ImageFilter.GaussianBlur(20 * SS))
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0)); shadow.putalpha(sh)
    lay = Image.alpha_composite(lay, shadow); lay.paste(disc, (M, M), disc)
    dr = ImageDraw.Draw(lay); c = S / 2
    r1 = (D / 2 + 6) * SS; prog = ease2io(cl((t - .1) / .7))
    if prog > 0:
        dr.arc((c - r1, c - r1, c + r1, c + r1), -90, -90 + 360 * prog, fill=GOLD + (255,), width=3 * SS)
    o2 = .55 * ease2o(cl((t - .3) / .8)); r2 = (D / 2 + 24) * SS * (.94 + .06 * ease2o(cl((t - .3) / .8)))
    if o2 > 0:
        ring2 = Image.new("RGBA", (S, S)); ImageDraw.Draw(ring2).ellipse((c - r2, c - r2, c + r2, c + r2), outline=GOLD + (int(255 * o2),), width=max(2, int(1.2 * SS)))
        lay = Image.alpha_composite(lay, ring2)
    # scale + opacity, back to 1x
    sz = max(2, round(S / SS * scale)); lay = lay.resize((sz, sz), Image.LANCZOS)
    if op < 1:
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * op)))
    canvas = Image.new("RGBA", (W, H)); canvas.paste(lay, (round(CX - sz / 2), round(CY - sz / 2)), lay)
    if idx in TAG:
        tg = TAG_IM.resize((TAG_IM.width // SS, TAG_IM.height // SS), Image.LANCZOS)
        to = cl((t - .3) / .3) * (1 - u_out)
        if to > 0:
            tg.putalpha(tg.getchannel("A").point(lambda v: int(v * to)))
            canvas.paste(tg, (CX - tg.width // 2, CY + D // 2 + 30), tg)
    return canvas


TAG_IM = tag_layer(*TAG[0])
out = sys.argv[1]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "prores_ks", "-profile:v", "4", "-pix_fmt", "yuva444p10le", out], stdin=subprocess.PIPE)
blank = bytes(W * H * 4); f = 0
for idx, (a, b) in enumerate(P.CIRCLES):
    while f < a:
        enc.stdin.write(blank); f += 1
    for src in frames(a, b - a):
        enc.stdin.write(circle_frame(src, f, a, b, idx).tobytes()); f += 1
    print("circle", idx, a, b, flush=True)
while f < P.END:
    enc.stdin.write(blank); f += 1
enc.stdin.close(); enc.wait(); print("wrote", out, f, "frames")
