"""Reel 13 (dunyaSystem): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut.
Back to back: the incoming clip sits on the track ABOVE and fades in over the outgoing one (artisan -> potter, office -> packing)."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
B = R / "broll"
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames
WARM = {"bx_office_v1": "colorchannelmixer=rr=1.08:bb=0.90,"}  # slope white balance towards the warm Felix office (U118/V138)
FIT = "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',"  # centre 9:16 window (the hand clip is 1440x2732)

# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_market_v1", "india_vegetable_market_prices_pexels-39883632.mp4", 1.0, 138, 189, True, True, "V2"),
    ("bx_rupees_v1", "india_rupee_notes_hands_pexels-19498134.mp4", 0.5, 222, 285, True, True, "V2"),
    ("bx_artisan_v1", "elderly_artisan_crafting_clay_pexels-36292410.mp4", 0.5, 312, 362, True, False, "V2"),
    ("bx_potter_v1", "potter_hands_wheel_teaching_pexels-37637990.mp4", 6.0, 362, 414, True, True, "V3"),
    ("bx_office_v1", "indian_man_office_pensive_folder_pexels-7581269.mp4", 0.5, 426, 498, True, False, "V2"),  # cool/neutral: warmed (WARM)
    ("bx_packing_v1", "indian_man_packing_box_office_pexels-7581327.mp4", 1.0, 498, 558, True, True, "V3"),
    ("bx_hand_v1", "man_looking_at_his_hand_pexels-10204157.mp4", 2.0, 660, 711, True, True, "V2"),
    ("bx_urdu_v1", "hand_writing_urdu_notebook_pexels-6391735.mp4", 1.0, 813, 858, True, True, "V2"),
    ("bx_study_v1", "young_man_writing_notes_study_pexels-7125842.mp4", 1.0, 945, 999, True, True, "V2"),
]
if __name__ == "__main__":
    import sys
    for name, src, ss, rin, rout, fin, fout, _ in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        n = (rout - rin) + D  # 4 frames of handle each side
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"fps=30,{WARM.get(name, '')}{FIT}scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - 4 / 30:.4f}", "-i", str(B / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - D // 2)
