"""Reel 0562 cover (the designed look of the 0534/0540 covers): master frame 1010 at native size, Roman Urdu headline above his head
(behind the cutout), blurred dark wall + vignette, light bottom fade, gold label + tagline, Felix Only Logo top right.
No grade polynomial here: the reel's look is a light CDL on the Adjustment Clip. Run from the repo root: python -X utf8 videos/0562/work/cover.py"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
sys.path.insert(0, "scripts")
import editorial_mg as E

R = "videos/0562"; W, H = 1080, 1920
SRC_F = 1010                          # master frame: eyes to camera, pointing at the viewer
S, HEAD_TOP_SRC, HEAD_TOP = 1.0, 600, 600      # native framing, used whole
WHITE, GOLD, INK = (255, 255, 255), (244, 196, 48), (14, 10, 6)
C = f"{R}/work/cover"; XCUT = 2.0
os.makedirs(C, exist_ok=True)


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


t = SRC_F / 30
if not os.path.exists(f"{C}/m{SRC_F}.png"):
    run("-ss", f"{t:.4f}", "-i", f"{R}/work/IMG_0562_cfr30_v1.mov", "-frames:v", "1", "-update", "1", f"{C}/m{SRC_F}.png")
if not os.path.exists(f"{C}/cut{SRC_F}.mov"):
    run("-ss", f"{t - 2 / 30:.4f}", "-i", f"{R}/work/IMG_0562_cfr30_v1.mov", "-frames:v", "5", "-vf", "scale=1080:1920",
        "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"{C}/seg{SRC_F}.mp4")
    subprocess.run(f"npx --yes hyperframes@0.8.160 remove-background seg{SRC_F}.mp4 -o cut{SRC_F}.mov", shell=True, check=True, cwd=C,
                   stdout=subprocess.DEVNULL)
    run("-i", f"{C}/cut{SRC_F}.mov", "-vf", "select=eq(n\\,2),alphaextract", "-frames:v", "1", "-update", "1", f"{C}/a{SRC_F}.png")

full = Image.open(f"{C}/m{SRC_F}.png").convert("RGB")                      # 2160x3840
alpha = Image.open(f"{C}/a{SRC_F}.png").convert("L").resize(full.size, Image.LANCZOS)
_ramp = Image.new("L", (full.width, 1)); _ramp.putdata([int(255 * min(1, max(0, (XCUT - x / full.width) / 0.05))) for x in range(full.width)])
from PIL import ImageChops as _IC
alpha = _IC.multiply(alpha, _ramp.resize(full.size))      # the second man at the right edge is not on the cover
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
# keep the desk: below his forearms the real frame stays (sharp), so he is not a floating torso
desk = Image.new("L", (1, H)); desk.putdata([int(255 * min(1, max(0, (yy - 1150) / 130))) for yy in range(H)])
mask = ImageChops.lighter(mask, desk.resize((W, H)))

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
f1 = font("serif", 124, 720); f2 = font("serifi", 96, 760)
put(lambda d: d.text((W / 2, 384), "Aam ya khaas?", font=f1, fill=255, anchor="ma"), WHITE)
put(lambda d: d.text((W / 2, 504), "Thakna mana hai.", font=f2, fill=255, anchor="ma"), GOLD)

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
LAB = "AVERAGE NAHI. KHAAS BANO."; fl = font("sans", 40, 750); tr = .2 * 40
lw = sum(probe.textlength(c, font=fl) for c in LAB) + tr * (len(LAB) - 1)


def lab(dr):
    x = (W - lw) / 2
    for c in LAB:
        dr.text((x, 1500), c, font=fl, fill=255); x += probe.textlength(c, font=fl) + tr


put(lab, GOLD)
put(lambda dr: dr.rounded_rectangle((W / 2 - 300, 1566, W / 2 + 300, 1574), 4, fill=255), GOLD, layers=((6, .6, 4),))
f3 = font("serif", 66, 700)
put(lambda dr: dr.text((W / 2, 1584), "Jab tak kuch ban nahi jaate.", font=f3, fill=255, anchor="ma"), WHITE)

lg = Image.open("videos/0435/work/logo/felix_only_shadow.png").convert("RGBA").crop((600, 0, 1080, 320))
lg = lg.resize((int(lg.width * .9), int(lg.height * .9)), Image.LANCZOS)
canvas.alpha_composite(lg, (W - lg.width + 8, 205))

out = canvas.convert("RGB")
out.save(f"{R}/cover_v1_1080x1920.png"); out.crop((0, 240, 1080, 1680)).save(f"{R}/cover_v1_grid_1080x1440.png")
print("saved cover v1")
