"""Reel 0540 cover (same designed look as the final 0534 cover v8): master frame 1690 (eyes to camera, mouth at rest) at native size,
shifted down so the Roman Urdu headline sits above his head (tails behind the cutout), blurred dark wall + vignette, light bottom scrim,
label + tagline, Felix Only Logo top right. Run from the repo root: python -X utf8 videos/0540/work/cover.py"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
sys.path.insert(0, "scripts")
import editorial_mg as E

R = "videos/0540"; W, H = 1080, 1920
SRC_F = 1690                          # master frame: eyes to camera, hand raised
S, HEAD_TOP_SRC, HEAD_TOP = 1.0, 595, 840      # he sits close to the lens: shrink him and extend the wall behind
WHITE, GOLD, INK = (255, 255, 255), (244, 196, 48), (14, 10, 6)
C = f"{R}/work/cover"


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


t = SRC_F / 30
if not os.path.exists(f"{C}/m{SRC_F}.png"):
    run("-ss", f"{t:.4f}", "-i", f"{R}/work/IMG_0540_cfr30_v1.mov", "-frames:v", "1", "-update", "1", f"{C}/m{SRC_F}.png")
if not os.path.exists(f"{C}/cut{SRC_F}.mov"):
    run("-ss", f"{t - 2 / 30:.4f}", "-i", f"{R}/work/IMG_0540_cfr30_v1.mov", "-frames:v", "5", "-vf", "scale=1080:1920",
        "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"{C}/seg{SRC_F}.mp4")
    subprocess.run(f"npx --yes hyperframes@0.8.160 remove-background seg{SRC_F}.mp4 -o cut{SRC_F}.mov", shell=True, check=True, cwd=C,
                   stdout=subprocess.DEVNULL)
    run("-i", f"{C}/cut{SRC_F}.mov", "-vf", "select=eq(n\\,2),alphaextract", "-frames:v", "1", "-update", "1", f"{C}/a{SRC_F}.png")

full = Image.open(f"{C}/m{SRC_F}.png").convert("RGB")                      # 2160x3840
# the user's grade (their Adjustment Clip), measured by work/grade_fit.py from the graded check render: cubic RGB polynomial
import itertools, numpy as np
_K = np.load(f"{R}/work/grade_fit.npy"); _x = np.asarray(full, np.float32).reshape(-1, 3) / 255
_y = np.zeros_like(_x)
for _n, (_i, _j, _k) in enumerate(t for t in itertools.product(range(4), repeat=3) if sum(t) <= 3):
    _y += (_x[:, 0] ** _i * _x[:, 1] ** _j * _x[:, 2] ** _k)[:, None] * _K[_n].astype(np.float32)
full = Image.fromarray((np.clip(_y, 0, 1) * 255 + .5).astype(np.uint8).reshape(full.height, full.width, 3))
alpha = Image.open(f"{C}/a{SRC_F}.png").convert("L").resize(full.size, Image.LANCZOS)
k = S * W / full.width                                                    # master px -> cover px
ox, oy = round(W / 2 - 540 * S), round(HEAD_TOP - HEAD_TOP_SRC * S)
size = (round(full.width * k), round(full.height * k))
big = full.resize(size, Image.LANCZOS); biga = alpha.resize(size, Image.LANCZOS)
frame = Image.new("RGB", (W, H)); frame.paste(big, (ox, oy))
mask = Image.new("L", (W, H)); mask.paste(biga, (ox, oy))
edge = Image.new("L", (W, H), 0); ImageDraw.Draw(edge).rectangle((ox + 70, 0, ox + size[0] - 70, oy + size[1] - 90), fill=255)
edge = edge.filter(ImageFilter.GaussianBlur(34))                          # feather where the shrunk frame ends (arms, lap)
mask = mask.point(lambda v: 255 if v > 150 else 0).filter(ImageFilter.MinFilter(11)).filter(ImageFilter.GaussianBlur(2.2))   # choke the pale fringe
from PIL import ImageChops
pass  # S = 1.0: the frame is used whole, nothing to feather

# background: the same framing, blurred and darkened, warm, with a vignette
bg = full.crop((0, 0, 1000, 1778)).resize((W, H), Image.LANCZOS)      # wall only (the wood slats left of the window): no ghost of him
bg = bg.filter(ImageFilter.GaussianBlur(26))
bg = ImageEnhance.Brightness(bg).enhance(.50); bg = ImageEnhance.Color(bg).enhance(.85)
vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse((-260, 120, W + 260, H + 300), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(220))
canvas = Image.composite(bg, Image.new("RGB", (W, H), INK), vig).convert("RGBA")   # vignette kept (user)


def font(kind, size, wght):
    f = ImageFont.truetype(os.path.join(E.FONTS, E._F[kind]), size)
    f.set_variation_by_axes([144, wght, 0, 0] if kind in ("serif", "serifi") else [wght])
    return f


def put(draw_fn, colour, layers=((3, .95, 2), (9, .85, 6), (26, .7, 16))):   # heavier letter shadow: no scrim under the type
    m = Image.new("L", (W, H)); draw_fn(ImageDraw.Draw(m))
    for blur, kk, dy in layers:
        a = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v, kk=kk: int(v * kk))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a); canvas.alpha_composite(sh, (0, dy))
    c = Image.new("RGBA", (W, H), colour + (255,)); c.putalpha(m); canvas.alpha_composite(c)


probe = ImageDraw.Draw(Image.new("L", (1, 1)))
# headline above his head (behind the cutout)
f1 = font("serif", 150, 720); f2 = font("serifi", 128, 760)
put(lambda d: d.text((W / 2, 392), "Sales ki job", font=f1, fill=255, anchor="ma"), WHITE)
put(lambda d: d.text((W / 2, 540), "kyun nahi karte?", font=f2, fill=255, anchor="ma"), GOLD)

# him, sharp, with a soft dark halo so he separates from the wall
halo = mask.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .55))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(halo); canvas.alpha_composite(sh, (0, 10))
person = ImageEnhance.Contrast(frame).enhance(1.06).convert("RGBA"); person.putalpha(mask)
canvas.alpha_composite(person)

# bottom fade + "draw the line" block
fade = Image.new("L", (W, H)); d = ImageDraw.Draw(fade)
for yy in range(1380, H):
    d.line([(0, yy), (W, yy)], fill=int(150 * min(1, (yy - 1380) / 420) ** 1.2))
canvas = Image.composite(Image.new("RGBA", (W, H), INK + (255,)), canvas, fade)   # user: "a little subtle bottom scrim" (max ~59 %)
LAB = "SABR. JAWABDEHI. TARGETS."; fl = font("sans", 40, 750); tr = .2 * 40
lw = sum(probe.textlength(c, font=fl) for c in LAB) + tr * (len(LAB) - 1)


def lab(dr):
    x = (W - lw) / 2
    for c in LAB:
        dr.text((x, 1500), c, font=fl, fill=255); x += probe.textlength(c, font=fl) + tr


put(lab, GOLD)
put(lambda dr: dr.rounded_rectangle((W / 2 - 300, 1566, W / 2 + 300, 1574), 4, fill=255), GOLD, layers=((6, .6, 4),))
f3 = font("serif", 66, 700)
put(lambda dr: dr.text((W / 2, 1584), "Zyada paise sales wale kamate.", font=f3, fill=255, anchor="ma"), WHITE)

lg = Image.open("videos/0435/work/logo/felix_only_shadow.png").convert("RGBA").crop((600, 0, 1080, 320))
lg = lg.resize((int(lg.width * .9), int(lg.height * .9)), Image.LANCZOS)
canvas.alpha_composite(lg, (W - lg.width + 8, 205))

out = canvas.convert("RGB")
out.save(f"{R}/cover_v3_1080x1920.png"); out.crop((0, 240, 1080, 1680)).save(f"{R}/cover_v3_grid_1080x1440.png")
print("saved cover v2")
