"""Reel 14 (barkat): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut.
Back to back: workers -> helpless man, the later clip sits on the track ABOVE and fades in over the earlier one.
Stock is darker/cooler than the bright Felix office (YAVG ~155): each clip gets a light eq lift (GRADE)."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
B = R / "broll"
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames
GRADE = {
    "bx_card_v1": "eq=gamma=1.45:saturation=1.3,",
    "bx_shop_v1": "eq=gamma=1.12:saturation=0.85,",
    "bx_workers_v1": "colorchannelmixer=rr=1.03:bb=0.96,eq=gamma=0.96,",
    "bx_helpless_v1": "eq=gamma=1.2:saturation=1.15,",
    "bx_friends_v1": "eq=gamma=1.22:saturation=1.3,",
    "bx_tough_v1": "eq=gamma=1.1:saturation=1.35,",
}
FIT = "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',"  # centre 9:16 window (the workers clip is 4K landscape -> 1215x2160)

# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_card_v1", "card_payment_terminal_pexels-7669652.mp4", 1.0, 167, 219, True, True, "V2"),          # payment nahi rokna
    ("bx_shop_v1", "indian_saree_shop_busy_pexels-40080138.mp4", 0.3, 369, 420, True, True, "V2"),        # business khud grow
    ("bx_workers_v1", "indian_textile_factory_workers_pexels-31657638.mp4", 2.0, 543, 600, True, False, "V2"),  # staff ki salary
    ("bx_helpless_v1", "desperate_man_head_in_hands_pexels-8557550.mp4", 1.0, 600, 663, True, True, "V3"),  # majboor, ladna mushkil
    ("bx_friends_v1", "indian_coworkers_laughing_pexels-7581242.mp4", 2.0, 759, 813, True, True, "V2"),   # jinko achhe se jaante
    ("bx_tough_v1", "indian_man_shouting_phone_pexels-7581268.mp4", 3.0, 891, 942, True, True, "V2"),     # jo tedha dikhta
]
if __name__ == "__main__":
    import sys
    for name, src, ss, rin, rout, fin, fout, _ in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        n = (rout - rin) + D  # 4 frames of handle each side
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"fps=30,{GRADE.get(name, '')}{FIT}scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - 4 / 30:.4f}", "-i", str(B / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - D // 2)
