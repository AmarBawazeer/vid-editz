"""Reel 0554: presenter face track on the CFR source (OpenCV YuNet, every frame at 540x960). The presenter = the largest face
left of x 0.78 (a second man sits at the right edge). Writes work/face.json: per SOURCE frame x, y (face-box centre) and w
(box width), normalised 0-1 of the frame, smoothed (so crops and the face circle never jitter).
usage: python -X utf8 videos/0554/work/face_track.py"""
import json, os, subprocess, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "IMG_0554_cfr30_v1.mov")
W, H = 540, 960
det = cv2.FaceDetectorYN.create(os.path.join(HERE, "..", "..", "..", "assets", "models", "face_detection_yunet_2023mar.onnx"), "", (W, H), 0.6, 0.3, 50)
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
xs, ys, ws, miss = [], [], [], 0
last = (0.5, 0.5, 0.2)
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    _, f = det.detect(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    c = [r for r in (f if f is not None else []) if (r[0] + r[2] / 2) / W < 0.78]
    if c:
        r = max(c, key=lambda r: r[2] * r[3]); last = ((r[0] + r[2] / 2) / W, (r[1] + r[3] / 2) / H, r[2] / W)
    else: miss += 1
    xs.append(last[0]); ys.append(last[1]); ws.append(last[2])


def smooth(v, k):
    v = np.asarray(v, float); pad = np.pad(v, k // 2, mode="edge")
    return np.convolve(pad, np.ones(k) / k, mode="valid")


out = {"x": [round(float(v), 4) for v in smooth(xs, 21)], "y": [round(float(v), 4) for v in smooth(ys, 21)], "w": [round(float(v), 4) for v in smooth(ws, 45)]}
json.dump(out, open(os.path.join(HERE, "face.json"), "w"))
print(len(xs), "frames, missed", miss)
for a in range(0, len(xs), 150): print(a, out["x"][a], out["y"][a], out["w"][a])
