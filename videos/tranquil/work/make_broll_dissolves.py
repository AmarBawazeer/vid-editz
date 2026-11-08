"""Reel 12 (Tranquil by Felix): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut.
Back-to-back pairs: the clip on the track ABOVE carries the dissolve (fade in over the clip below, or fade out to reveal it)."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
B = R / "broll"
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames

# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_fields_v1", "man_walking_open_green_fields_pexels-38316212.mp4", 0.5, 167, 287, True, True, "B-roll A"),  # jab ye land dekhne gaya / pehli nazar
    ("bx_machinery_v1", "machinery_red_earth_hills_pexels-32208156.mp4", 8.0, 624, 729, True, False, "B-roll A"),  # dekh lenge sochke venture start kara
    ("bx_engineers_v1", "engineers_reviewing_plans_site_pexels-35168473.mp4", 3.0, 729, 806, True, True, "B-roll B"),  # chalte chalte seekhne ko mil raha
    ("bx_house_v1", "house_lush_garden_aerial_pexels-37894441.mp4", 1.5, 884, 971, True, False, "B-roll A"),  # jab shape mein aa jayega, khushi
    ("bx_building_v1", "indian_house_construction_mixer_pexels-26288493.mp4", 5.0, 971, 1046, True, True, "B-roll B"),  # log plots lekar ghar bana rahe
    ("bx_site_aerial_v1", "aerial_construction_site_red_soil_pexels-33388930.mp4", 4.0, 1106, 1152, True, True, "B-roll A"),  # venture ke development ki wajah se
]
if __name__ == "__main__":
    for name, src, ss, rin, rout, fin, fout, _ in clips:
        n = (rout - rin) + D  # 4 frames of handle each side
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"fps=30,scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - 4 / 30:.4f}", "-i", str(B / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - D // 2)
