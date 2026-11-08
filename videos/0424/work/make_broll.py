"""Reel 0424 B-roll -> 1080x1920 ProRes 4444, 8-frame alpha dissolves centred on the cut, settle zoom 1.07 -> 1.0.
Back to back: the later clip sits on the track above (V3) and dissolves over the earlier one (V2)."""
import subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; ROOT = R.parents[1]; S = ROOT / "assets/stock/video/r0424"
OUT = R / "broll_fx"; OUT.mkdir(exist_ok=True); D = 8
SLOW = {"bx_sacks": "setpts=1.2*PTS,"}
# name, src, src start s, record in, record out (timeline frames), fade in, fade out, track
clips = [
    ("bx_harvest", "pexels_35652655.mp4", 0.6, 236, 336, True, True, "V2"),
    ("bx_mill", "pexels_39146536.mp4", 1.0, 507, 571, True, False, "V2"),
    ("bx_rice", "pexels_6366604.mp4", 8.0, 571, 680, True, True, "V3"),
    ("bx_cooker", "pexels_37856645.mp4", 5.5, 699, 790, True, False, "V2"),
    ("bx_sacks", "pexels_34780860.mp4", 0.0, 790, 970, True, False, "V3"),
    ("bx_farmer", "pexels_34668611.mp4", 2.0, 970, 1095, True, True, "V2"),
]
if __name__ == "__main__":
    for name, src, ss, rin, rout, fin, fout, _ in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        head = D // 2; n = (rout - rin) + head + D // 2
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"{SLOW.get(name, '')}fps=30,crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin: vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout: vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, ss - head / 30):.4f}", "-i", str(S / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}_v2.mov")], check=True)
        print(name, n, "frames, record", rin - head, flush=True)
