"""Reel 11 (competition): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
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
    ("bx_hyd_towers_v1", "hyderabad_boulders_towers_aerial_pexels-30704433.mp4", 12.0, 28, 88, True, False, "B-roll A"),
    ("bx_residential_v1", "residential_towers_aerial_pexels-39204540.mp4", 5.0, 88, 136, True, True, "B-roll B"),
    ("bx_engineers_v1", "indian_engineers_blueprints_pexels-37198879.mp4", 3.0, 136, 220, False, True, "B-roll A"),
    ("bx_handshake_v1", "indian_businessman_handshake_pexels-7413796.mp4", 1.0, 297, 346, True, False, "B-roll A"),
    ("bx_sunrise_v1", "sunrise_skyline_tall_tower_pexels-39760513.mp4", 2.0, 346, 428, True, True, "B-roll B"),
    # the outro dissolves in over the crowd from 647, so the crowd runs on under it with no fade-out
    ("bx_queue_v1", "indian_crowd_station_pexels-34573797.mp4", 18.5, 590, 660, True, False, "B-roll A"),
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
