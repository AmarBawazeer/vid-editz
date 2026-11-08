"""Reel 08 (genz): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve in/out + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut.
A clip followed back to back by another (which dissolves in on the track above) skips its fade-out and runs
4 frames past the cut so it sits under the whole incoming dissolve."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
B = R / "broll"
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames

# name, source, src start (s), record in/out (timeline frames @30), base crop, fade in, fade out, track
clips = [
    ("bx_flag_v1", "woman_twirling_india_flag_pexels-8491610.mp4", 1.6, 21, 59, "", True, True, "V2"),
    ("bx_home_v1", "two_indian_women_phone_home_pexels-8811006.mp4", 4.0, 109, 128, "", True, False, "V2"),
    ("bx_office_v1", "young_man_working_desk_back_pexels-7125805.mp4", 4.0, 128, 152, "", True, True, "V3"),
    ("bx_typing_v1", "young_man_typing_laptop_pexels-7125832.mp4", 2.0, 172, 217, "", True, False, "V2"),
    ("bx_lounge_v1", "man_lounging_office_chair_pexels-7255742.mp4", 3.0, 217, 271, "crop=1350:2400:225:960,", True, True, "V3"),
    ("bx_focus_v1", "young_man_focused_laptop_pexels-7125813.mp4", 2.0, 303, 340, "", True, True, "V2"),
]
if __name__ == "__main__":
    for name, src, ss, rin, rout, base, fin, fout, _ in clips:
        n = (rout - rin) + D  # 4 frames of handle each side
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"fps=30,{base}scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - 4 / 30:.4f}", "-i", str(B / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - D // 2)
