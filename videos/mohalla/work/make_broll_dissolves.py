"""Reel 09 (mohalla): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut.
Back to back: the incoming clip either sits on the track ABOVE and fades in (outgoing skips its fade-out),
or sits BELOW without a fade-in while the outgoing one fades out over it (London -> Hong Kong)."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
B = R / "broll"
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames
LAND = "crop=1215:2160:{x}:0,"  # 9:16 window out of a 3840x2160 landscape clip

# name, source, src start (s), record in/out (timeline frames @30), base crop, fade in, fade out, track
clips = [
    ("bx_charminar_v1", "charminar_aerial_orbit_pexels-29719767.mp4", 8.0, 26, 64, LAND.format(x=980), True, False, "V2"),
    ("bx_plane_v1", "airplane_window_sunset_hand_pexels-10588604.mp4", 0.3, 64, 104, "", True, True, "V3"),
    ("bx_mohalla_v1", "charminar_night_market_pexels-20031164.mp4", 2.0, 122, 192, LAND.format(x=1427), True, False, "V2"),
    ("bx_london_v1", "london_busy_high_street_pexels-37904766.mp4", 1.0, 192, 300, "", True, True, "V3"),
    ("bx_hongkong_v1", "hongkong_neon_street_taxi_pexels-39839156.mp4", 0.5, 300, 362, "", False, True, "V2"),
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
