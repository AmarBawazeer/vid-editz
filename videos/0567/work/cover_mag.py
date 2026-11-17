"""Reel 0567 cover v1 (copied from 0569 cover_mag.py), MAGAZINE style (user, 2026-11-16: "make the cover more fancy with the magazine style text"): the same type as the
reel's pop-ups (gen_ed.py): tall Instrument Serif (letter-spacing -0.035em, scaleY 1.12), a Pinyon Script capital at 2x, one yellow
italic accent (#FFD60A) with a drawn underline, white type with layered soft letter shadows, no plate.
Reads: "Do your work *right,*" / giant "Respect" BEHIND his head (depth word, the cut-out in front) / "follows." / label.
Master frame 1820 (eyes to camera, pointing at the viewer), native size. Logo top right, smaller so the headline has room.
Writes cover_v2_1080x1920.png + cover_v2_grid_1080x1440.png (3:4 grid crop y 240-1680). Run from the repo root."""
import os, sys
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont
sys.path.insert(0, "scripts")
import editorial_mg as E

R = "videos/0567"; W, H = 1080, 1920; VER = 1; SRC_F = 584
C = f"{R}/work/cover"; FD = "videos/0562/gfx/editorial-test/assets/fonts"
WHITE, YEL, INK = (255, 255, 255), (255, 214, 10), (12, 9, 6)
SERIF = lambda s: ImageFont.truetype(f"{FD}/InstrumentSerif-Regular.ttf", s)
SERIFI = lambda s: ImageFont.truetype(f"{FD}/InstrumentSerif-Italic.ttf", s)
SCRIPT = lambda s: ImageFont.truetype(f"{FD}/PinyonScript-Regular.ttf", s)
TUCK = {"D": -0.04, "R": -0.05, "E": -0.05, "f": 0}

frame = Image.open(f"{C}/m{SRC_F}.png").convert("RGB")
mask = Image.open(f"{C}/a{SRC_F}.png").convert("L").resize((W, H), Image.LANCZOS)
mask = mask.point(lambda v: 255 if v > 150 else 0).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.6))
keep = Image.new("L", (1, H)); keep.putdata([int(255 * min(1, max(0, (yy - 1290) / 120))) for yy in range(H)])
mask = ImageChops.lighter(mask, keep.resize((W, H)))

# background: the real room, softened and dimmed so white type reads; vignette to ink at the edges
bg = frame.filter(ImageFilter.GaussianBlur(7))
bg = ImageEnhance.Brightness(bg).enhance(.50); bg = ImageEnhance.Color(bg).enhance(.85)
vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse((-300, 60, W + 300, H + 360), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(240))
canvas = Image.composite(bg, Image.new("RGB", (W, H), INK), vig).convert("RGBA")


def line(x, base, size, segs):
    """one magazine line: segs = [(text, kind)], kind '' | 'sc' (script capital on the first letter) | 'acc' (yellow italic + underline).
    Returns {colour: L mask} already stretched 1.12 tall about the baseline."""
    m = {WHITE: Image.new("L", (W, H)), YEL: Image.new("L", (W, H))}
    cx = x; ls = -0.035 * size; uls = []
    for si, (text, kind) in enumerate(segs):
        if si: cx += SERIF(size).getlength(" ") + ls
        col = YEL if kind == "acc" else WHITE; d = ImageDraw.Draw(m[col]); x0 = cx
        chars = list(text)
        if kind == "sc":
            f = SCRIPT(2 * size); c = chars.pop(0)
            d.text((cx, base + .05 * size), c, font=f, fill=255, anchor="ls")
            cx += f.getlength(c) + TUCK.get(c, -.05) * 2 * size
        f = SERIFI(size) if kind == "acc" else SERIF(size)
        for i, c in enumerate(chars):
            d.text((cx, base), c, font=f, fill=255, anchor="ls")
            cx += f.getlength(c) + ls
        if kind == "acc": uls.append((x0 + .02 * (cx - x0), cx + .02 * (cx - x0)))
    k = 1.12; tf = (1, 0, 0, 0, 1 / k, base - base / k)
    out = {c: v.transform((W, H), Image.AFFINE, tf, Image.BICUBIC) for c, v in m.items()}
    d = ImageDraw.Draw(out[YEL])
    for a, b in uls:
        d.rounded_rectangle((a, base + .14 * size, b, base + .14 * size + 9), 5, fill=255)
    return out


def paint(masks, shadows=((0, 3, .30), (2, 3, .68), (6, 16, .62), (18, 48, .55))):
    global canvas
    allm = Image.new("L", (W, H))
    for v in masks.values(): allm = ImageChops.lighter(allm, v)
    for dy, blur, op in shadows:
        a = allm.filter(ImageFilter.GaussianBlur(blur)).point(lambda v, op=op: int(v * op))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(a); canvas.alpha_composite(sh, (0, dy))
    for col, v in masks.items():
        c = Image.new("RGBA", (W, H), col + (255,)); c.putalpha(v); canvas.alpha_composite(c)


def width(size, segs):
    w = 0; ls = -0.035 * size
    for si, (text, kind) in enumerate(segs):
        if si: w += SERIF(size).getlength(" ") + ls
        t = text
        if kind == "sc": w += SCRIPT(2 * size).getlength(t[0]) + TUCK.get(t[0], -.05) * 2 * size; t = t[1:]
        f = SERIFI(size) if kind == "acc" else SERIF(size)
        w += sum(f.getlength(c) + ls for c in t)
    return w


# 1) the depth word, BEHIND him: his head (top y ~615) hides only the lower part of the middle letters
big = [("Exit", "")]; bs = 310
paint(line((W - width(bs, big)) / 2, 662, bs, big), shadows=((0, 4, .35), (4, 10, .55), (14, 40, .5)))

# 2) him, sharp, with a soft dark halo
halo = mask.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * .55))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(halo); canvas.alpha_composite(sh, (0, 10))
person = ImageEnhance.Contrast(frame).enhance(1.06).convert("RGBA"); person.putalpha(mask)
canvas.alpha_composite(person)

# 3) bottom ink fade for the closing word and the label
fade = Image.new("L", (W, H)); d = ImageDraw.Draw(fade)
for yy in range(1150, H):
    d.line([(0, yy), (W, yy)], fill=int(175 * min(1, (yy - 1150) / 400) ** 1.2))
canvas = Image.composite(Image.new("RGBA", (W, H), INK + (255,)), canvas, fade)

# 4) the headline in front: zigzag like the pop-ups
hl = [("Entry", "sc"), ("is", ""), ("easy.", "acc")]
paint(line((W - width(100, hl)) / 2 - 20, 390, 100, hl))
paint(line(W - 52 - width(170, [("is", ""), ("tough.", "")]), 1470, 170, [("is", ""), ("tough.", "")]))

# 5) label: thin yellow rule + tracked caps
fl = ImageFont.truetype(os.path.join(E.FONTS, E._F["sans"]), 36); fl.set_variation_by_axes([700])
LAB = "20 YEARS · ONE LESSON"; tr = .2 * 36
probe = ImageDraw.Draw(Image.new("L", (1, 1)))
lw = sum(probe.textlength(c, font=fl) for c in LAB) + tr * (len(LAB) - 1)
lm = Image.new("L", (W, H)); d = ImageDraw.Draw(lm); x = (W - lw) / 2
for c in LAB:
    d.text((x, 1572), c, font=fl, fill=255); x += probe.textlength(c, font=fl) + tr
rm = Image.new("L", (W, H)); ImageDraw.Draw(rm).rounded_rectangle((W / 2 - 220, 1540, W / 2 + 220, 1545), 3, fill=255)
paint({WHITE: lm, YEL: rm}, shadows=((2, 3, .6), (6, 14, .5)))

# 6) logo, top right, smaller
lg = Image.open("videos/0435/work/logo/felix_only_shadow.png").convert("RGBA").crop((600, 0, 1080, 320))
lg = lg.resize((int(lg.width * .62), int(lg.height * .62)), Image.LANCZOS)
canvas.alpha_composite(lg, (W - lg.width + 6, 222))

out = canvas.convert("RGB")
out.save(f"{R}/cover_v{VER}_1080x1920.png"); out.crop((0, 240, 1080, 1680)).save(f"{R}/cover_v{VER}_grid_1080x1440.png")
print("saved cover", VER)
