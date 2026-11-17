"""Reel 0540 B-roll -> 1080x1920 ProRes 4444 with baked alpha dissolves (8 f) + a slow cinematic push-in 1.0 -> 1.10.
Rule: a jump cut must sit INSIDE a B-roll's fully opaque stretch (>= 6 f from any dissolve). Each clip covers [rin, rout).
b2 and b6 (lower track BA) have no fade-out: b3 and b7 (upper, BB) dissolve in over them."""
import subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = R / "broll"; D = 8; VER = 2
CUTS = [137, 213, 386, 475, 518, 554, 648, 790, 869, 918, 979, 1079, 1131, 1161, 1244]
# name, source, src start s, rin, rout, fade in, fade out, track, crop centre x
clips = [
    ("b1_pitch", "src_7581173.mp4", 2.0, 228, 300, True, True, "BA", 0.5),
    ("b2_targets", "src_7812414.mp4", 3.0, 425, 500, True, False, "BA", 0.5),
    ("b3_failure", "src_7581274.mp4", 1.0, 490, 590, True, True, "BB", 0.5),
    ("b4_management", "src_7581210.mp4", 2.0, 704, 780, True, True, "BA", 0.5),
    ("b5_deal", "src_7414173.mp4", 1.0, 846, 908, True, True, "BA", 0.5),
    ("b6_salary", "src_8134703.mp4", 4.0, 1090, 1185, True, False, "BA", 0.5),
    ("b7_accounts", "src_8479268.mp4", 3.0, 1175, 1236, True, True, "BB", 0.5),
]
rout = lambda c: c[4]


def opaque(c):
    return c[3] + (D if c[5] else 0), c[4] - (D if c[6] else 0)


def check():
    for cut in CUTS:
        cov = [c for c in clips if c[3] <= cut < c[4]]
        if not cov:
            print(f"cut {cut}: no B-roll (zoom-through / punch-in)"); continue
        ok = any(opaque(c)[0] <= cut - 6 and cut + 6 <= opaque(c)[1] for c in cov)
        print(f"cut {cut}: {'OK ' if ok else 'BAD'} " + ", ".join(f"{c[0]} opaque {opaque(c)}" for c in cov))


if __name__ == "__main__":
    check()
    if "--check" in sys.argv:
        sys.exit()
    for name, src, ss, rin, ro, fin, fout, _, cx in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        n = ro - rin
        z = f"1+0.10*on/{n}"
        crop = f"crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':'(iw-min(iw,ih*9/16))*{cx}':'(ih-min(ih,iw*16/9))/2'"
        vf = (f"fps=30,{crop},scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin: vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout: vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(OUT / src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}_v{VER}.mov")], check=True)
        print(name, n, "frames, record", rin, flush=True)
