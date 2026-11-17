"""Reel 0554 B-roll -> 1080x1920 ProRes 4444 with baked alpha dissolves (8 f) + a slow cinematic push-in 1.0 -> 1.10.
Rule: a jump cut must sit INSIDE a B-roll's fully opaque stretch (>= 6 f from any dissolve). Each clip covers [rin, rout).
No two clips overlap on this reel, so everything sits on B-roll A. The face circle (make_circle.py) rides on each clip."""
import subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = R / "broll"; D = 8; VER = 1
CUTS = [66, 203, 317, 376, 542, 645, 754, 786, 850, 939, 1058, 1114, 1222, 1304]
# name, source, src start s, rin, rout, fade in, fade out, track, crop centre x
clips = [
    ("b1_goldfire", "src_6263477.mp4", 0.6, 92, 152, True, True, "BA", 0.5),      # "sone ko aag mein jalna padta"
    ("b2_hardship", "src_8558445.mp4", 1.0, 326, 392, True, True, "BA", 0.5),     # "museebaton ka saamna" (covers cut 376)
    ("b3_work", "src_35332006.mp4", 0.3, 585, 665, True, True, "BA", 0.5),        # "sirf kaam karna, sar jhuka ke" (covers cut 645)
    ("b4_dream", "src_11272939.mp4", 2.0, 790, 866, True, True, "BA", 0.5),       # "dream karte rehna achhe time ke baare mein" (covers cut 850)
    ("b5_dua", "src_15357599.mp4", 8.0, 955, 1012, True, True, "BA", 0.5),        # "Allah aapko kuch achha banana chah raha hai"
    ("b6_future", "src_30704433.mp4", 6.0, 1286, 1350, True, True, "BA", 0.5),    # "aap sabka future bahut bright" (covers cut 1304)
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
