"""Reel 0565 layout check: for each check frame, the real backdrop frame (same filter as make_backdrop.py) and the real cut-out frame,
as PNGs in work/chk. gen_ed.py --check then lays the text between them and `hyperframes snapshot` shows the true composite.
usage (repo root): python -X utf8 videos/0565/work/chk.py"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders"); C = os.path.join(HERE, "chk")
sys.path.insert(0, HERE)
import make_backdrop as MB
import gen_ed as GE
FRAMES = [int(x) for x in sys.argv[1:]] or [96, 300, 348, 425, 448, 500, 780, 1260, 1300, 1340, 1440]
os.makedirs(C, exist_ok=True)
for f in FRAMES:
    k, (a, b) = next((k, v) for k, v in GE.STRETCH.items() if v[0] <= f < v[1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, "base_v1.mp4"), "-vf", f"select=eq(n\\,{f}),{MB.LOOK}", "-frames:v", "1", "-update", "1",
                    os.path.join(C, f"bd_{f}.png")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(RN, f"cutout_{k}_v1.mov"), "-vf", f"select=eq(n\\,{f - a}),format=rgba", "-frames:v", "1", "-update", "1",
                    os.path.join(C, f"cut_{f}.png")], check=True)
json.dump(FRAMES, open(os.path.join(C, "frames.json"), "w")); print("check frames", FRAMES)
