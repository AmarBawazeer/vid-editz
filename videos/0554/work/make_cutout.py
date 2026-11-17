"""Reel 0554: presenter cutouts (alpha ProRes) for the stretches where a giant word sits BEHIND him. Each is cut from the Camera clip
of that piece (same zoom, same frames), so it lines up 1:1 on the Cutout track. usage: python -X utf8 make_cutout.py hook taraqqi"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); W = os.path.join(HERE, "cut"); VER = 1
JOBS = {"hook": ("cam_P01_v1.mov", 0, 66), "taraqqi": ("cam_P03_v1.mov", 43, 114)}       # camera clip, first frame, end frame (exclusive): record 0-66 and 246-317
os.makedirs(W, exist_ok=True)
for k in sys.argv[1:]:
    cam, a, b = JOBS[k]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(RN, "cam", cam), "-vf", f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS",
                    "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", "-r", "30", os.path.join(W, f"seg_{k}.mp4")], check=True)
    out = os.path.abspath(os.path.join(RN, f"cutout_{k}_v{VER}.mov"))
    subprocess.run(f'npx --yes hyperframes@0.8.160 remove-background seg_{k}.mp4 -o "{out}"', shell=True, check=True, cwd=W, stdout=subprocess.DEVNULL)
    print("wrote", out, b - a, "frames", flush=True)
