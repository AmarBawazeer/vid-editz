"""Reel 0565: presenter cutouts (alpha ProRes) for the stretches where a giant word sits BEHIND him. Each is cut from the Camera clip
of that piece (same zoom, same frames), so it lines up 1:1 on the Cutout track. usage: python -X utf8 make_cutout.py hook taraqqi"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); W = os.path.join(HERE, "cut"); VER = 1
JOBS = {"hook": (0, 110), "ask": (254, 522), "double": (717, 802), "care": (1182, 1463)}       # record frames [a, b) of work/base_v1.mp4
os.makedirs(W, exist_ok=True)
for k in sys.argv[1:]:
    a, b = JOBS[k]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, "base_v1.mp4"), "-vf", f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS",
                    "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", "-r", "30", os.path.join(W, f"seg_{k}.mp4")], check=True)
    out = os.path.abspath(os.path.join(RN, f"cutout_{k}_v{VER}.mov"))
    subprocess.run(f'npx --yes hyperframes@0.8.160 remove-background seg_{k}.mp4 -o "{out}"', shell=True, check=True, cwd=W, stdout=subprocess.DEVNULL)
    print("wrote", out, b - a, "frames", flush=True)
