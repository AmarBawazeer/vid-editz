"""Reel 07: B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve in/out + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the original cut so each dissolve is centred on the cut."""
import subprocess
from pathlib import Path

N7 = Path(__file__).resolve().parents[1]
B = N7 / "broll"
OUT = N7 / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames

# name, source, src start (s), frames, base framing (ffmpeg crop on the source or ""), fade in, fade out
clips = [
    ("bx_tired_v1", "tired_man_laptop_rubbing_eyes_pexels-7262656.mp4", 15.6 - 4 / 30, 46, "crop=1271:2259:444:1543,", True, True),
    ("bx_ink_v1", "dark_ink_bloom_water_pexels-7565636.mp4", 2.0 - 4 / 30, 86, "", True, True),
    ("bx_study_v1", "man_studying_late_night_library_pexels-6549985.mp4", 0.48 - 4 / 30, 76, "", True, False),  # summit dissolves in on top
    ("bx_summit_v1", "man_reaching_summit_ridge_pexels-17114433.mp4", 120 / 29.97 - 4 / 30, 62, "", True, True),
]
for name, src, ss, n, base, fin, fout in clips:
    z = f"1+0.07*pow(1-on/{n},2)"
    vf = (f"fps=30,{base}scale=2160:3840,setsar=1,"
          f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
    if fin:
        vf += f",fade=t=in:s=0:n={D}:alpha=1"
    if fout:
        vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.4f}", "-i", str(B / src), "-vf", vf, "-frames:v", str(n), "-an",
                    "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
    print(name, n, "frames")
