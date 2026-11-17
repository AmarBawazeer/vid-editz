"""Reel 0534 cover v5 (user 2026-11-12: plain English headline, NO bottom scrim on the cover, a different, higher-quality picture):
master frame 566 (4K, eyes to camera, mouth at rest) used whole, as shot (no cutout, no blur, no vignette, no scrim), with a light
contrast grade. Headline in the wall space above his head in the house look (white Fraunces, black outline, gold italic, letter shadow).
Run from the repo root: python -X utf8 videos/0534/work/cover_v5.py -> cover_v5_1080x1920.png + cover_v5_grid_1080x1440.png"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
sys.path.insert(0, "scripts")
import editorial_mg as E

R = "videos/0534"; W, H = 1080, 1920; SRC_F = 566
WHITE, GOLD = (255, 255, 255), (244, 196, 48)
C = f"{R}/work/cover"; png = f"{C}/m{SRC_F}.png"
if not os.path.exists(png):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{SRC_F / 30:.4f}", "-i", f"{R}/work/IMG_0534_cfr30_v1.mov", "-frames:v", "1", "-update", "1", png], check=True)
im = Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS)          # 2160x3840 -> 1080x1920: supersampled, sharp
im = ImageEnhance.Contrast(im).enhance(1.10); im = ImageEnhance.Brightness(im).enhance(.94); im = ImageEnhance.Color(im).enhance(1.06)
im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=45, threshold=2))
canvas = im.convert("RGBA")


def font(kind, size, wght):
    f = ImageFont.truetype(os.path.join(E.FONTS, E._F[kind]), size)
    f.set_variation_by_axes([144, wght, 0, 0])
    return f


def put(text, xy, f, colour, stroke=11):
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).text(xy, text, font=f, fill=255, anchor="ma", stroke_width=stroke, stroke_fill=255)
    for blur, k, dy in ((3, .7, 4), (10, .55, 10), (28, .45, 22)):               # layered shadow on the letters only
        a = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v, k=k: int(v * k))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a); canvas.alpha_composite(sh, (0, dy))
    ImageDraw.Draw(canvas).text(xy, text, font=f, fill=colour + (255,), anchor="ma", stroke_width=stroke, stroke_fill=(0, 0, 0, 255))


put("Do business", (W / 2, 418), font("serif", 132, 760), WHITE)
put("with heart.", (W / 2, 548), font("serifi", 176, 740), GOLD)

lg = Image.open("videos/0435/work/logo/felix_only_shadow.png").convert("RGBA").crop((600, 0, 1080, 320))
lg = lg.resize((int(lg.width * .9), int(lg.height * .9)), Image.LANCZOS)
canvas.alpha_composite(lg, (W - lg.width + 8, 190))
out = canvas.convert("RGB")
out.save(f"{R}/cover_v5_1080x1920.png"); out.crop((0, 240, 1080, 1680)).save(f"{R}/cover_v5_grid_1080x1440.png")
print("saved cover v5")
