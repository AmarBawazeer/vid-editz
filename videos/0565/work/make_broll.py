"""Reel 0565 B-roll -> 1080x1920 ProRes 4444 with baked alpha dissolves (8 f) + a slow cinematic push-in 1.0 -> 1.10.
Rule: a jump cut must sit INSIDE a B-roll's fully opaque stretch (>= 6 f from any dissolve). Each clip covers [rin, rout).
b3 dissolves over the tail of b2, so it sits on B-roll B (the lower clip does not fade out there). The face circle (make_circle.py) rides on each clip."""
import subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = R / "broll"; D = 8; VER = 1
CUTS = [117, 212, 248, 271, 308, 355, 435, 466, 508, 563, 667, 711, 787, 949, 1049, 1070, 1176, 1276, 1315, 1353]
# name, source, src start s, rin, rout, fade in, fade out, track, crop centre x
clips = [
    ("b1_factory", "src_40033587.mp4", 0.4, 132, 240, True, True, "BA", 0.5),     # "jiske sales ki wajah se company chalti aur profit bhi bahut deti" (covers cut 212)
    ("b2_goodtimes", "src_6913282.mp4", 3.6, 524, 612, True, False, "BA", 0.5),   # "achha chala waqt hawa mein udte" (covers cut 563); b3 dissolves over its tail
    ("b3_leaving", "src_9365579.mp4", 2.0, 604, 706, True, True, "BB", 0.5),      # "lose kar dete apne best performer ko, baad mein pachtate" (covers cut 667)
    ("b4_saudi", "src_35626508.mp4", 0.5, 918, 1000, True, True, "BA", 0.5),      # "jo Saudi mein best performers the" (covers cut 949)
    ("b5_callback", "src_8347248.mp4", 1.0, 1034, 1168, True, True, "BA", 0.45),  # "nikal diya, phir bade bade offer deke bulane ki koshish" (covers cuts 1049, 1070)
]
# one face circle per unbroken B-roll stretch: (name, first B-roll frame, last B-roll frame)
CIRCLES = [("b1_factory", 132, 240), ("b2b3", 524, 706), ("b4_saudi", 918, 1000), ("b5_callback", 1034, 1168)]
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
