"""Reel 0562 backdrop for the words behind him (user, 2026-11-15: "when doing the word behind the person, dim the background a
little or blur it"). For each behind-word stretch: the same frames as the picture (work/base_v2.mov), softly blurred and dimmed,
as an alpha ProRes 4444 clip that eases in and out. It sits on the "Backdrop" track UNDER the Behind text and the Cutout, so the
wall and desk go soft and darker, the giant word reads, and he stays sharp and bright in front (the Cutout is untouched footage).
Under the Grade track like every footage-type layer.  usage: python -X utf8 videos/0562/work/make_backdrop.py"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); VER = 1
BLUR, DIM, SAT = 9, 0.66, 0.9
# name: (first frame, end frame (exclusive), fade-in frames (0 = on from the first frame), fade-out frames)
JOBS = {"hook": (0, 57, 0, 8), "goals": (175, 232, 8, 10)}
for k, (a, b, fi, fo) in JOBS.items():
    n = b - a
    vf = (f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,gblur=sigma={BLUR},eq=brightness={(DIM - 1) * 0.5:.3f}:contrast={DIM + 0.22:.2f}:saturation={SAT},"
          "format=yuva444p10le")
    if fi: vf += f",fade=t=in:s=0:n={fi}:alpha=1"
    if fo: vf += f",fade=t=out:s={n - fo}:n={fo}:alpha=1"
    out = os.path.join(RN, f"backdrop_{k}_v{VER}.mov")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, "base_v2.mov"), "-vf", vf, "-an", "-c:v", "prores_ks", "-profile:v", "4444",
                    "-pix_fmt", "yuva444p10le", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    print("wrote", out, n, "frames, record", a)
