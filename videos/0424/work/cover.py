"""Minimal editorial cover for reel 0424: real frame, soft bottom fade, tracked Geist label, Fraunces headline, gold hairline, Felix logo.
Usage: python -X utf8 cover.py <frame.png> <label> <line1> <line2_italic_gold> <out_prefix>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = 'C:/Users/user/Downloads/larp/'
frame, label, l1, l2, out = sys.argv[1:6]
W, H = 1080, 1920
IVORY, GOLD, INK = (251, 243, 226), (227, 176, 75), (20, 15, 9)

img = Image.open(frame).convert('RGB').resize((W, H))
# soft bottom fade (covers only) so the type reads; no box
fade = Image.new('L', (W, H), 0)
d = ImageDraw.Draw(fade)
for y in range(860, H):
    d.line([(0, y), (W, y)], fill=int(238 * min(1, ((y - 860) / 560)) ** 1.4))
img = Image.composite(Image.new('RGB', (W, H), INK), img, fade)


def serif(size, italic=False, wght=500):
    f = ImageFont.truetype(R + ('assets/fonts/fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf' if italic else 'assets/fonts/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf'), size)
    try:
        f.set_variation_by_axes([144, wght, 0, 0])  # opsz, wght, SOFT, WONK
    except Exception:
        pass
    return f


def sans(size, wght=500):
    f = ImageFont.truetype(R + 'assets/fonts/geist/Geist[wght].ttf', size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def tracked(draw, cx, y, text, font, fill, track):
    ws = [draw.textlength(c, font=font) for c in text]
    total = sum(ws) + track * (len(text) - 1)
    x = cx - total / 2
    for c, w in zip(text, ws):
        draw.text((x, y), c, font=font, fill=fill)
        x += w + track


def shadowed(base, xy, text, font, fill, anchor='ma'):
    sh = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text(xy, text, font=font, fill=(0, 0, 0, 150), anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    base.alpha_composite(sh)
    ImageDraw.Draw(base).text(xy, text, font=font, fill=fill, anchor=anchor)


canvas = img.convert('RGBA')
d = ImageDraw.Draw(canvas)
# inside the 3:4 grid crop (y 240-1680)
lab = Image.new('RGBA', (W, H), (0, 0, 0, 0))
tracked(ImageDraw.Draw(lab), W / 2, 1268, label.upper(), sans(30, 600), (0, 0, 0, 220), 7)
canvas.alpha_composite(lab.filter(ImageFilter.GaussianBlur(5)))
d = ImageDraw.Draw(canvas)
tracked(d, W / 2, 1268, label.upper(), sans(30, 600), GOLD, 7)
d.line([(W / 2 - 160, 1322), (W / 2 + 160, 1322)], fill=GOLD, width=2)
f1 = serif(118)
while d.textlength(l1, font=f1) > 960:
    f1 = serif(f1.size - 4)
shadowed(canvas, (W / 2, 1350), l1, f1, IVORY)
f2 = serif(f1.size, italic=True)
while d.textlength(l2, font=f2) > 960:
    f2 = serif(f2.size - 4, italic=True)
shadowed(canvas, (W / 2, 1350 + int(f1.size * 1.08)), l2, f2, GOLD)

logo = Image.open(R + 'assets/brand/Felix REALESTATE GOLD BLACK.png').convert('RGBA')
s = 300 / logo.width
logo = logo.resize((300, int(logo.height * s)), Image.LANCZOS)
canvas.alpha_composite(logo, (W - 300 - 50, 210))

canvas = canvas.convert('RGB')
canvas.save(out + '_1080x1920.png')
canvas.crop((0, 240, 1080, 1680)).save(out + '_grid_1080x1440.png')
print('saved', out)
