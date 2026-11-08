"""Reel 0435 B-roll -> 1080x1920 ProRes 4444 with baked alpha dissolves (8 f) + ease-out settle zoom 1.07 -> 1.0.
Rule (user 2026-11-07): a jump cut in the footage must sit INSIDE a B-roll's fully opaque stretch, never under a
dissolve. Each clip covers [rin, rout) exactly (rin = first frame of its fade-in). Back-to-back clips alternate
tracks BA (lower) / BB (upper); the lower clip is already opaque when the upper one fades out over it.
Run with no args for all, or names. Prints the cut-margin check."""
import subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = R / "broll"; D = 8
CUTS = [66, 109, 216, 379, 484, 653, 717, 762, 817, 1004, 1075, 1181, 1256, 1378]
# name, source, src start s, rin, rout, fade in, fade out, track, crop centre x (0-1) for landscape sources
clips = [
    ("b1_charminar", "src_14590277.mp4", 1.0, 95, 166, True, False, "BA", 0.30),
    ("b2_oldcity_arch", "src_35758005.mp4", 6.0, 158, 232, True, True, "BB", 0.45),
    ("b3_coins_hidden", "src_8103766.mp4", 1.0, 638, 680, True, False, "BA", 0.5),
    ("b4_father_son", "src_9116976.mp4", 2.0, 672, 750, True, True, "BB", 0.5),
    ("b5_old_man_leaves", "src_38556219.mp4", 5.0, 736, 784, False, False, "BA", 0.5),
    ("b6_papers_signed", "src_8814707.mp4", 3.0, 776, 845, True, True, "BB", 0.5),
    ("b7_serving_others", "src_36579417.mp4", 2.0, 1160, 1245, True, True, "BA", 0.5),
]


def opaque(c):
    _, _, _, rin, rout, fin, fout, _, _ = c
    return rin + (D if fin else 0), rout - (D if fout else 0)


def check():
    for cut in CUTS:
        cov = [c for c in clips if c[3] <= cut < c[4]]
        if not cov:
            continue
        # visible top layer at the cut must be opaque with >= 6 f margin, or a lower opaque clip under it
        ok = any(opaque(c)[0] + 6 <= cut < opaque(c)[1] - 6 + 1 for c in cov) or \
             any(opaque(c)[0] <= cut - 6 and cut + 6 <= opaque(c)[1] for c in cov)
        print(f"cut {cut}: {'OK ' if ok else 'BAD'} " + ", ".join(f"{c[0]} opaque {opaque(c)}" for c in cov))


if __name__ == "__main__":
    check()
    if "--check" in sys.argv:
        sys.exit()
    for name, src, ss, rin, rout, fin, fout, _, cx in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        n = rout - rin
        z = f"1+0.07*pow(1-on/{n},2)"
        crop = f"crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':'(iw-min(iw,ih*9/16))*{cx}':'(ih-min(ih,iw*16/9))/2'"
        vf = (f"fps=30,{'hflip,' if name[:2] in ('b4', 'b5') else ''}{crop},scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin: vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout: vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(OUT / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}_v1.mov")], check=True)
        print(name, n, "frames, record", rin, flush=True)
