"""Reel 12 v2: the user's own Tranquil site footage replaces every stock shot that showed land (user request 2026-10-23).
iPhone HLG 4K portrait -> SDR (zscale + mobius tonemap, then a warm/contrast grade to match the presenter: Y~150-170, SAT~14-25),
then the same treatment as make_broll_dissolves.py: 1080x1920 ProRes 4444, 8-frame alpha dissolve centred on the cut, settle zoom 1.07->1.0.
The stock house (future farmhouse) and Indian house-construction shots stay from v1 (bx_house_v1 / bx_building_v1)."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
OUT = R / "broll_fx"
D = 8
HLG = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
       "tonemap=mobius:param=0.5:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
       "eq=contrast=1.18:brightness=-0.06:saturation=1.7:gamma=0.9,colorbalance=rm=0.04:bm=-0.05:rh=0.03:bh=-0.04")
# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_boundary_v2", "IMG_4346.MOV", 0.6, 167, 287, True, True, "B-roll A"),    # jab ye land dekhne gaya: Abid + team walk the boundary
    ("bx_land_pan_v2", "IMG_4350.MOV", 0.3, 624, 729, True, False, "B-roll A"),   # venture start kara: palms + ploughed plot
    ("bx_team_site_v2", "IMG_4350.MOV", 7.4, 729, 806, True, True, "B-roll B"),   # chalte chalte seekhne ko: team on the plot
    ("bx_trees_v2", "IMG_4350.MOV", 4.3, 1106, 1152, True, True, "B-roll A"),     # venture ke development ki wajah se: trees on the plot
]
if __name__ == "__main__":
    for name, src, ss, rin, rout, fin, fout, _ in clips:
        n = (rout - rin) + D
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"{HLG},fps=30,scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - 4 / 30:.4f}", "-i", str(R / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - D // 2)
