"""Reel 10 (rainwater): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut.
Arid riverbed -> gulmohar avenue are back to back: the avenue sits on the track ABOVE and fades in over it."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
B = R / "broll"
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames

# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_monsoon_v1", "monsoon_downpour_indian_street_pexels-40294367.mp4", 2.0, 72, 128, True, True, "V2"),
    ("bx_tombs_v1", "hyderabad_qutub_shahi_tombs_pexels-27370852.mp4", 1.0, 375, 423, True, True, "V2"),
    ("bx_arid_v1", "arid_cracked_riverbed_aerial_pexels-15340967.mp4", 3.0, 507, 609, True, False, "V2"),
    ("bx_avenue_v1", "gulmohar_tree_lined_avenue_pexels-34447215.mp4", 4.0, 609, 690, True, True, "V3"),
    ("bx_planting_v1", "planting_sapling_gloves_pexels-8544160.mp4", 2.5, 732, 789, True, True, "V2"),
    ("bx_tap_v1", "brass_tap_running_water_pexels-13556489.mp4", 5.0, 1076, 1131, True, True, "V2"),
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
