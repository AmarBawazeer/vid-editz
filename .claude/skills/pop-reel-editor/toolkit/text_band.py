"""A big bold line (a phone number, a website) on a full-width 40% black band: 1080x1920 transparent PNG for its own track.
The text is fitted to x 70-1010 because Instagram crops the sides on iPhones; the band itself runs edge to edge.
$VPY -X utf8 scripts/text_band.py "+00 00000 00000" renders/phone_band.png [y0 y1]          (default band y 1516-1644)"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TXT, out = sys.argv[1], sys.argv[2]
Y0, Y1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1516, 1644)
W, X0, X1, S = 1080, 70, 1010, 3                          # S = supersample
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos", "_kit", "assets", "fonts", "Montserrat-Black.ttf")
lo, hi = 40.0, 200.0
for _ in range(30):
    mid = (lo + hi) / 2
    a, _t, b, _b = ImageFont.truetype(F, mid * S).getbbox(TXT)
    lo, hi = (mid, hi) if (b - a) / S < X1 - X0 else (lo, mid)
font = ImageFont.truetype(F, lo * S)
a, t, b, bot = font.getbbox(TXT)
x, y = X0 * S - a, (Y0 + Y1) * S / 2 - (t + bot) / 2
band = Image.new("RGBA", (W, 1920), (0, 0, 0, 0))
band.paste((0, 0, 0, round(255 * 0.40)), (0, Y0, W, Y1))
sh = Image.new("L", (W * S, 1920 * S), 0)
ImageDraw.Draw(sh).text((x, y + 3 * S), TXT, font=font, fill=120)
sh = sh.resize((W, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(4))
band.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, 1920), 0),) * 3 + (sh,)))
tx = Image.new("L", (W * S, 1920 * S), 0)
ImageDraw.Draw(tx).text((x, y), TXT, font=font, fill=255)
tx = tx.resize((W, 1920), Image.LANCZOS)
band.alpha_composite(Image.merge("RGBA", (Image.new("L", (W, 1920), 255),) * 3 + (tx,)))
band.save(out)
print("size", round(lo, 1), "ink x", tx.getbbox()[0], "-", tx.getbbox()[2], "->", out)
