"""Reel 0439 cover: the user's graded frame 760 (pointing at camera), a giant navy "12 AM" behind his head (cutout in front), soft bottom fade,
bold white serif headline + Felix-gold italic with layered letter shadows (no plates), Felix Only Logo + soft shadow.
All type inside the 3:4 grid crop (y 240-1680). Writes ../cover_1080x1920.png + ../cover_grid_1080x1440.png"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, "scripts")
import editorial_mg as E

R = "videos/0439"; W, H = 1080, 1920; F = 760
NAVY, WHITE, GOLD, INK = (11, 27, 51), (255, 255, 255), (244, 196, 48), (16, 12, 8)


def grab(src, n, fmt):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", fmt, "-"],
                         capture_output=True, check=True).stdout
    return Image.frombytes("RGBA" if fmt == "rgba" else "RGB", (W, H), raw[:W * H * (4 if fmt == "rgba" else 3)])


def font(kind, size, wght):
    f = ImageFont.truetype(os.path.join(E.FONTS, E._F[kind]), size)
    f.set_variation_by_axes([144, wght, 0, 0] if kind in ("serif", "serifi") else [wght])
    return f


def shadow_text(base, draw_fn, layers=((2, .7, 2), (8, .6, 6), (24, .45, 14))):
    """draw_fn(draw) paints white glyph masks; returns them composited with a layered drop shadow"""
    m = Image.new("L", (W, H)); draw_fn(ImageDraw.Draw(m))
    for blur, k, dy in layers:
        a = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v, k=k: int(v * k))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a)
        base.alpha_composite(sh, (0, dy))
    return m


bg = grab(f"{R}/work/graded.mov", F, "rgb24").convert("RGBA")
cut_raw = grab(f"{R}/work/cover/cut760.mov", F - 755, "rgba")
person = bg.copy(); person.putalpha(cut_raw.getchannel("A"))          # graded pixels, cutout alpha

# giant word behind him (navy, weight 760, soft shadow)
word = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(word)
fw = font("serif", 420, 760)
WORD = "12 AM"
tw_ = wd.textlength(WORD, font=fw) + 0.02 * 420 * (len(WORD) - 1)
while tw_ > 1000:
    fw = font("serif", fw.size - 10, 760); tw_ = wd.textlength(WORD, font=fw) + 0.02 * fw.size * (len(WORD) - 1)
x = (W - tw_) / 2; y = 520
for c in WORD:
    wd.text((x, y), c, font=fw, fill=NAVY + (255,)); x += wd.textlength(c, font=fw) + 0.02 * fw.size
wsh = word.getchannel("A").filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .35))
canvas = bg.copy()
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(wsh); canvas.alpha_composite(sh, (0, 12))
canvas.alpha_composite(word)
canvas.alpha_composite(person)

# soft bottom fade (cover only) so the headline reads
fade = Image.new("L", (W, H)); d = ImageDraw.Draw(fade)
for yy in range(980, H):
    d.line([(0, yy), (W, yy)], fill=int(235 * min(1, (yy - 980) / 560) ** 1.5))
canvas = Image.composite(Image.new("RGBA", (W, H), INK + (255,)), canvas, fade)

# headline block inside the grid crop
LAB, L1, L2 = "MISSION CHABUTRA · HYDERABAD", "Out all night?", "Choose your friends."
fl, f1, f2 = font("sans", 36, 650), font("serif", 132, 680), font("serifi", 132, 620)
probe = ImageDraw.Draw(Image.new("L", (1, 1)))
while max(probe.textlength(L1, font=f1), probe.textlength(L2, font=f2)) > 960:
    f1, f2 = font("serif", f1.size - 4, 680), font("serifi", f2.size - 4, 620)
tr = 0.2 * 36; lw = sum(probe.textlength(c, font=fl) for c in LAB) + tr * (len(LAB) - 1)
Y0 = 1250


def label(dr, fill=255):
    x = (W - lw) / 2
    for c in LAB:
        dr.text((x, Y0), c, font=fl, fill=fill); x += probe.textlength(c, font=fl) + tr


m = shadow_text(canvas, label); g = Image.new("RGBA", (W, H), GOLD + (255,)); g.putalpha(m); canvas.alpha_composite(g)
rule = Image.new("RGBA", (W, H)); ImageDraw.Draw(rule).line([(W / 2 - 170, Y0 + 58), (W / 2 + 170, Y0 + 58)], fill=GOLD + (255,), width=3)
canvas.alpha_composite(rule)
m = shadow_text(canvas, lambda dr: dr.text((W / 2, Y0 + 82), L1, font=f1, fill=255, anchor="ma"))
w_ = Image.new("RGBA", (W, H), WHITE + (255,)); w_.putalpha(m); canvas.alpha_composite(w_)
m = shadow_text(canvas, lambda dr: dr.text((W / 2, Y0 + 82 + int(f1.size * 1.12)), L2, font=f2, fill=255, anchor="ma"))
g = Image.new("RGBA", (W, H), GOLD + (255,)); g.putalpha(m); canvas.alpha_composite(g)

# Felix Only Logo + its soft shadow, top right inside the grid crop
lg = Image.open("videos/0435/work/logo/felix_only_shadow.png").convert("RGBA").crop((600, 0, 1080, 320))
lg = lg.resize((int(lg.width * .9), int(lg.height * .9)), Image.LANCZOS)
canvas.alpha_composite(lg, (W - lg.width + 8, 205))

out = canvas.convert("RGB")
out.save(f"{R}/cover_1080x1920.png"); out.crop((0, 240, 1080, 1680)).save(f"{R}/cover_grid_1080x1440.png")
print("saved covers; label/headline sizes", fl.size, f1.size)
