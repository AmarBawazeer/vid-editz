"""Head positions from torchvision Keypoint R-CNN (CPU) on chosen time ranges.
head_track.py <video> <out.json> <fps> a-b [a-b ...]
Per sampled frame: list of heads {x, y, r, s} in display pixels: x/y = mean of the visible face keypoints
(nose, eyes, ears), r = half the ear-to-ear / eye spread estimate, s = person score. Sorted left to right."""
import json, subprocess, sys
import numpy as np, torch, torchvision

src, out, fps, ranges = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                               "-of", "json", src], capture_output=True, text=True).stdout)["streams"][0]
w, h = s["width"], s["height"]
AW = 540; AH = round(h * AW / w / 2) * 2; k = w / AW
torch.set_num_threads(4)
m = torchvision.models.detection.keypointrcnn_resnet50_fpn(weights="DEFAULT", box_score_thresh=0.6).eval()
res = []
for r in ranges:
    a, b = map(float, r.split("-"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", src, "-an", "-vf", f"fps={fps},scale={AW}:{AH}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, AH, AW, 3)
    with torch.no_grad():
        for i, f in enumerate(F):
            d = m([torch.from_numpy(f.copy()).permute(2, 0, 1).float() / 255])[0]
            heads = []
            for kp, ks, sc in zip(d["keypoints"], d["keypoints_scores"], d["scores"]):
                pts = [(float(kp[j][0]), float(kp[j][1])) for j in range(5) if float(ks[j]) > 1.0]
                if len(pts) < 2:
                    continue
                xs, ys = [p[0] for p in pts], [p[1] for p in pts]
                sh = [float(kp[j][1]) for j in (5, 6) if float(ks[j]) > 1.0]      # shoulders give the head size
                rr = (np.mean(sh) - np.mean(ys)) * 0.6 if sh else (max(xs) - min(xs))
                heads.append({"x": round(np.mean(xs) * k), "y": round(np.mean(ys) * k), "r": round(max(rr, 8) * k), "s": round(float(sc), 2)})
            heads.sort(key=lambda q: q["x"])
            res.append({"t": round(a + i / fps, 3), "heads": heads})
            print(f"{r} {i + 1}/{len(F)}", end="\r", flush=True)
json.dump({"w": w, "h": h, "fps": fps, "frames": res}, open(out, "w"), indent=0)
print("\nframes", len(res))
