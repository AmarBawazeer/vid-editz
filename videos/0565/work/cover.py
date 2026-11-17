"""Reel 0565 cover (the designed look of the 0534/0540/0562 covers): master frame 1627 at native size (pointing at the viewer), Roman Urdu
headline above his head (behind the cutout), blurred dark wall + vignette, light bottom fade, gold label + tagline, Felix Only Logo top right.
The source work copy is 1080x1920 (work/IMG_0565_cfr30_v2.mov). Run from the repo root: python -X utf8 videos/0565/work/cover.py"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops
sys.path.insert(0, "scripts")
import editorial_mg as E

R = "videos/0565"; W, H = 1080, 1920; VER = 2      # v2: English headline (user, 2026-11-15)
SRC_F = 1627                          # master frame: eyes to camera, pointing at the viewer
WHITE, GOLD, INK = (255, 255, 255), (244, 196, 48), (14, 10, 6)
C = f"{R}/work/cover"
os.makedirs(C, exist_ok=True)


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


SRC = f"{R}/work/IMG_0565_cfr30_v2.mov"
if not os.path.exists(f"{C}/m{SRC_F}.png"):
    run("-i", SRC, "-vf", f"select=eq(n\\,{SRC_F})", "-frames:v", "1", "-update", "1", f"{C}/m{SRC_F}.png")
if not os.path.exists(f"{C}/a{SRC_F}.png"):
    run("-i", SRC, "-vf", f"trim=start_frame={SRC_F - 2}:end_frame={SRC_F + 3},setpts=PTS-STARTPTS", "-r", "30", "-frames:v", "5",   # timestamps must start at 0
        "-an",
        "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", f"{C}/seg{SRC_F}.mp4")
    subprocess.run(f"npx --yes hyperframes@0.8.160 remove-background seg{SRC_F}.mp4 -o cut{SRC_F}.mov", shell=True, check=True, cwd=C,
                   stdout=subprocess.DEVNULL)
    run("-i", f"{C}/cut{SRC_F}.mov", "-vf", "select=eq(n\\,2),alphaextract", "-frames:v", "1", "-update", "1", f"{C}/a{SRC_F}.png")

frame = Image.open(f"{C}/m{SRC_F}.png").convert("RGB")                 # 1080x1920, native framing
mask = Image.open(f"{C}/a{SRC_F}.png").convert("L").resize((W, H), Image.LANCZOS)
mask = mask.point(lambda v: 255 if v > 150 else 0).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))   # choke the pale fringe
# keep the sofa: below his lap the real frame stays (sharp), so he is not a floating torso
keep = Image.new("L", (1, H)); keep.putdata([int(255 * min(1, max(0, (yy - 1420) / 160))) for yy in range(H)])
mask = ImageChops.lighter(mask, keep.resize((W, H)))

# background: the same frame, blurred and darkened (the wall and the map go soft), with a vignette
bg = frame.filter(ImageFilter.GaussianBlur(26))
bg = ImageEnhance.Brightness(bg).enhance(.46); bg = ImageEnhance.Color(bg).enhance(.85)
vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse((-260, 120, W + 260, H + 300), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(220))
canvas = Image.composite(bg, Image.new("RGB", (W, H), INK), vig).convert("RGBA")


def font(kind, size, wght):
    f = ImageFont.truetype(os.path.join(E.FONTS, E._F[kind]), size)
    f.set_variation_by_axes([144, wght, 0, 0] if kind in ("serif", "serifi") else [wght])
    return f


def put(draw_fn, colour, layers=((3, .95, 2), (9, .85, 6), (26, .7, 16))):   # letter shadow only: no scrim under the type
    m = Image.new("L", (W, H)); draw_fn(ImageDraw.Draw(m))
    for blur, kk, dy in layers:
        a = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v, kk=kk: int(v * kk))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a); canvas.alpha_composite(sh, (0, dy))
    c = Image.new("RGBA", (W, H), colour + (255,)); c.putalpha(m); canvas.alpha_composite(c)


probe = ImageDraw.Draw(Image.new("L", (1, 1)))
# headline above his head (head top y ~830 at native framing), clear of the logo (top right, ends y ~480)
f1 = font("serif", 132, 720); f2 = font("serifi", 104, 760)
put(lambda d: d.text((W / 2, 520), "Never lose", font=f1, fill=255, anchor="ma"), WHITE)
put(lambda d: d.text((W / 2, 660), "your hero.", font=f2, fill=255, anchor="ma"), GOLD)

# him, sharp, with a soft dark halo so he separates from the wall
halo = mask.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .55))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(halo); canvas.alpha_composite(sh, (0, 10))
person = ImageEnhance.Contrast(frame).enhance(1.06).convert("RGBA"); person.putalpha(mask)
canvas.alpha_composite(person)

# bottom fade + label block
fade = Image.new("L", (W, H)); d = ImageDraw.Draw(fade)
for yy in range(1380, H):
    d.line([(0, yy), (W, yy)], fill=int(150 * min(1, (yy - 1380) / 420) ** 1.2))
canvas = Image.composite(Image.new("RGBA", (W, H), INK + (255,)), canvas, fade)
LAB = "HERO PRODUCT · HERO EMPLOYEE"; fl = font("sans", 40, 750); tr = .2 * 40
lw = sum(probe.textlength(c, font=fl) for c in LAB) + tr * (len(LAB) - 1)


def lab(dr):
    x = (W - lw) / 2
    for c in LAB:
        dr.text((x, 1500), c, font=fl, fill=255); x += probe.textlength(c, font=fl) + tr


put(lab, GOLD)
put(lambda dr: dr.rounded_rectangle((W / 2 - 300, 1566, W / 2 + 300, 1574), 4, fill=255), GOLD, layers=((6, .6, 4),))
f3 = font("serif", 62, 700)
put(lambda dr: dr.text((W / 2, 1584), "Before you regret it.", font=f3, fill=255, anchor="ma"), WHITE)

lg = Image.open("videos/0435/work/logo/felix_only_shadow.png").convert("RGBA").crop((600, 0, 1080, 320))
lg = lg.resize((int(lg.width * .9), int(lg.height * .9)), Image.LANCZOS)
canvas.alpha_composite(lg, (W - lg.width + 8, 205))

out = canvas.convert("RGB")
out.save(f"{R}/cover_v{VER}_1080x1920.png"); out.crop((0, 240, 1080, 1680)).save(f"{R}/cover_v{VER}_grid_1080x1440.png")
print("saved cover", VER)
