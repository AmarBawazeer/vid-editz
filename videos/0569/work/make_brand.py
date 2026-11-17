"""Reel 0569 brand layers (the 0565 renders are gone, so they are rebuilt here):
  renders/logo_only_shadow_<END>f.mov  Felix Only Logo.png, top right inside x 612-1000 / y 50-295, soft drop shadow, alpha ProRes 4444, full reel length
  renders/outro_fadein_v1.mov          Felix End Card.mp4 frames 0-166 with a 12-frame alpha fade-in (it dissolves over the presenter)
  renders/cine_grain_120f_v1.mov       mid-grey film grain, 120 frames, for the Overlay-mode "Film grain" track
usage (repo root): python -X utf8 videos/0569/work/make_brand.py"""
import json, os, subprocess
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); BR = os.path.join(HERE, "..", "..", "..", "assets", "brand")
END = json.load(open(os.path.join(HERE, "plan.json")))["end"]; OUTRO_N, FADE = 167, 12
P4444 = ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]

# --- logo still with shadow
lg = Image.open(os.path.join(BR, "Felix Only Logo.png")).convert("RGBA"); lg = lg.crop(lg.getbbox())
BX0, BY0, BX1, BY1 = 612, 50, 1000, 295
k = min((BX1 - BX0) / lg.width, (BY1 - BY0) / lg.height); lg = lg.resize((round(lg.width * k), round(lg.height * k)), Image.LANCZOS)
x, y = BX1 - lg.width, BY0 + ((BY1 - BY0) - lg.height) // 2
fr = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
sh = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); a = lg.split()[3].point(lambda v: int(v * .55))
sh.paste(Image.new("RGBA", lg.size, (0, 0, 0, 255)), (x + 5, y + 7), a); sh = sh.filter(ImageFilter.GaussianBlur(9))
fr = Image.alpha_composite(sh, Image.new("RGBA", fr.size, (0, 0, 0, 0))); fr.alpha_composite(lg, (x, y))
png = os.path.join(HERE, "logo_frame.png"); fr.save(png)
out = os.path.join(RN, f"logo_only_shadow_{END}f.mov")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", png, "-frames:v", str(END), *P4444, out], check=True)
print("wrote", out, "logo box", (x, y, x + lg.width, y + lg.height))

# --- outro with alpha fade-in
out = os.path.join(RN, "outro_fadein_v1.mov")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(BR, "Felix End Card.mp4"), "-an", "-frames:v", str(OUTRO_N),
                "-vf", f"format=yuva444p10le,fade=t=in:s=0:n={FADE}:alpha=1", *P4444, out], check=True)
print("wrote", out)

# --- film grain
out = os.path.join(RN, "cine_grain_120f_v1.mov")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x808080:s=1080x1920:r=30", "-frames:v", "120",
                "-vf", "noise=alls=14:allf=t,gblur=sigma=0.6", "-c:v", "prores_ks", "-profile:v", "2", "-pix_fmt", "yuv422p10le", out], check=True)
print("wrote", out)
