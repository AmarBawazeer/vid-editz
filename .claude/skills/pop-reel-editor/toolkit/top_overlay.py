"""Temporary overlay pulled down from the top of the frame, its bottom edge fading out: a render, aerial or photo that shows
what the speaker is talking about while he stays on screen below it.
python -X utf8 scripts/top_overlay.py <src video or image> <out.mov> [--start 12.0] [--frames 156] [--height 700] [--fade 190]
                                      [--crop W:H:X:Y] [--disclaimer "text"]
Slides in over 18 frames (cubic ease), holds, slides out over the last 14. Alpha ProRes 4444 at 1080x1920: place it with
"record" on its own track in reel.json overlays. --crop picks the part of the source to show (it is then scaled to 1080 wide)."""
import argparse, os, subprocess, sys, tempfile

a = argparse.ArgumentParser()
a.add_argument("src"); a.add_argument("out")
a.add_argument("--start", type=float, default=0); a.add_argument("--frames", type=int, default=156)
a.add_argument("--height", type=int, default=700); a.add_argument("--fade", type=int, default=190)
a.add_argument("--crop"); a.add_argument("--disclaimer")
o = a.parse_args()

here = os.path.dirname(os.path.abspath(__file__))
font = os.path.join(here, "..", "videos", "_kit", "assets", "fonts", "Montserrat-Medium.ttf").replace("\\", "/").replace(":", "\\:")
n, h, f, T = o.frames, o.height, o.fade, o.frames / 30 + 0.2
still = o.src.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))
crop = f"crop={o.crop}," if o.crop else ""
fit = f"scale=1080:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:{h}"
text = ""
if o.disclaimer:
    t = o.disclaimer.replace("\\", "\\\\").replace("'", "’").replace(":", "\\:")
    text = (f",drawtext=fontfile='{font}':text='{t}':fontsize=19:fontcolor=white:x=(w-tw)/2:y={h - 200}"
            ":shadowcolor=black@0.7:shadowx=0:shadowy=1")
fc = f"""[0:v]fps=30,trim=end_frame={n},setpts=PTS-STARTPTS,{crop}{fit},setsar=1,format=rgba{text},format=rgba[f];
color=c=white:s=1080x{h}:r=30:d={T},format=gray,geq=lum='255*(1-pow(1-clip(({h}-Y)/{f}\\,0\\,1)\\,2))'[m];
[f][m]alphamerge[g];
color=c=black@0.0:s=1080x1920:r=30:d={T},format=rgba[base];
[base][g]overlay=x=0:y='if(lt(n\\,18)\\,-{h + 20}*pow(1-n/18\\,3)\\,if(gt(n\\,{n - 15})\\,-{h + 20}*pow((n-{n - 15})/14\\,3)\\,0))':eval=frame:format=rgb:alpha=straight,trim=end_frame={n},format=yuva444p10le[out]"""
fd, fcf = tempfile.mkstemp(suffix=".txt"); os.close(fd)
open(fcf, "w", encoding="utf-8").write(fc)
inp = ["-loop", "1", "-t", str(T), "-i", o.src] if still else ["-ss", str(o.start), "-i", o.src]
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-/filter_complex", fcf, "-map", "[out]", "-an",
                "-c:v", "prores_ks", "-profile:v", "4", "-pix_fmt", "yuva444p10le", "-alpha_bits", "16", o.out], check=True)
os.remove(fcf)
print("wrote", o.out, n, "frames")
