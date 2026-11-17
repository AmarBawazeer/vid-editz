"""Reel 0569 B-roll -> 1080x1920 ProRes 4444 with baked alpha dissolves (8 f) + a slow cinematic push-in 1.0 -> 1.10.
Rule: a jump cut must sit INSIDE a B-roll's fully opaque stretch (>= 6 f from any dissolve). Each clip covers [rin, rout).
b3 dissolves over the tail of b2, so it sits on B-roll B (the lower clip does not fade out there). The face circle (make_circle.py) rides on each clip."""
import subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = R / "broll"; D = 8; VER = 4
CUTS = [99, 172, 220, 329, 362, 403, 581, 605, 657, 799, 830, 985, 1082, 1198, 1276, 1448]
# name, source, src start s, rin, rout, fade in, fade out, track, crop centre x (0 = left edge of the crop window range, 1 = right)
clips = [   # positions as on the user's "0569 Edit" (they moved b3 by -2 f and removed b6)
    ("b1_doctor", "src_7579843.mp4", 3.0, 84, 190, True, True, "BA", 0.36),      # "...bimari ka / wo ilaaj karna / marij ko bolna" (covers the user's cut 99 and 172)
    ("b2_fees", "src_6693622.mp4", 0.3, 315, 376, True, True, "BA", 0.68),       # "extra fees ke liye position ka misuse na karna" (covers 329, 362)
    ("b3_news", "src_12345283.mp4", 0.4, 558, 672, True, True, "BA", 0.21),      # "journalist ... side lena kaam nahi" (covers 581, 605, 657)
    ("b4_class", "src_8108226.mp4", 1.0, 780, 848, True, True, "BA", 0.5),       # "next generation ki society shape hoti aapse" (covers 799, 830); v4: teacher in front of her class (user)
    ("b5_plots", "src_31296661.mp4", 2.0, 968, 1076, True, True, "BA", 0.5),     # "real estate ... ventures, taaki investment safe" (covers 985); fades out before the user's dissolve at 1082
]
# one face circle per unbroken B-roll stretch: (name, first B-roll frame, last B-roll frame)
CIRCLES = [("b1_doctor", 84, 190), ("b2_fees", 315, 376), ("b3_news", 558, 672), ("b4_class", 780, 848), ("b5_plots", 968, 1076)]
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
