"""Reel 0565 backdrop for the magazine text that sits behind him (user rule 2026-11-15, reel 0562: "when doing the word behind the
person, dim the background a little or blur it"). This shot has a WHITE wall, so white type needs it: for each text stretch the same
frames as the picture (work/base_v1.mp4), softly blurred and dimmed, as an alpha ProRes 4444 clip that eases in and out. It sits on
the "Backdrop" track UNDER the text and the Cutout, so the wall and the map go soft and darker, the white type reads, and he stays
sharp and bright in front (the Cutout is untouched footage). It is the whole picture going soft, not a plate behind the words.
Under the Grade track like every footage-type layer.  usage: python -X utf8 videos/0565/work/make_backdrop.py"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); VER = 2
# v2 (user, 2026-11-15: "the backdrop is glitchy, you don't have to blur the bg, just darken it"): a plain black layer at DARK
# opacity that fades in and out. It holds no picture, so it cannot drift against the footage. He stays bright (the Cutout is above it).
DARK = 0.45
BLUR, DIM, SAT = 9, 0.50, 0.9
LOOK = f"gblur=sigma={BLUR},eq=brightness={(DIM - 1) * 0.5:.3f}:contrast={DIM + 0.22:.2f}:saturation={SAT}"
# name: (first frame, end frame (exclusive), fade-in frames (0 = on from the first frame), fade-out frames)
JOBS = {"hook": (0, 110, 0, 8), "ask": (254, 522, 8, 8), "double": (717, 802, 8, 8), "care": (1182, 1463, 8, 0)}
if __name__ == "__main__":
    for k, (a, b, fi, fo) in JOBS.items():
        n = b - a
        vf = f"format=yuva444p10le,colorchannelmixer=aa={DARK}"
        if fi: vf += f",fade=t=in:s=0:n={fi}:alpha=1"
        if fo: vf += f",fade=t=out:s={n - fo}:n={fo}:alpha=1"
        out = os.path.join(RN, f"backdrop_{k}_v{VER}.mov")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={n / 30:.4f}", "-frames:v", str(n), "-vf", vf, "-an", "-c:v", "prores_ks", "-profile:v", "4444",
                        "-pix_fmt", "yuva444p10le", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
        print("wrote", out, n, "frames, record", a)
