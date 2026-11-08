"""Find the people in a video, sampled at N fps, CPU only (torchvision Faster R-CNN MobileNetV3, COCO 'person').
person_track.py <video> <out.json> [fps=3]
Writes {"fps": N, "w": W, "h": H, "frames": [{"t": s, "people": [[x0,y0,x1,y1,score], ...]}, ...]} in the video's
display pixels (rotation applied by ffmpeg). The head of a seated person is roughly the top 18 % of the box."""
import json, subprocess, sys
import numpy as np, torch, torchvision

src, out = sys.argv[1], sys.argv[2]
fps = float(sys.argv[3]) if len(sys.argv) > 3 else 3
probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation",
                        "-of", "json", src], capture_output=True, text=True).stdout
s = json.loads(probe)["streams"][0]
w, h = s["width"], s["height"]
rot = abs(int(next((d.get("rotation", 0) for d in s.get("side_data_list", []) if "rotation" in d), 0)))
if rot in (90, 270):
    w, h = h, w
AW = 360; AH = round(h * AW / w / 2) * 2                       # analyse small, report in full pixels
k = w / AW
raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-i", src, "-an", "-vf", f"fps={fps},scale={AW}:{AH}", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, AH, AW, 3)
torch.set_num_threads(4)
m = torchvision.models.detection.fasterrcnn_mobilenet_v3_large_fpn(weights="DEFAULT", box_score_thresh=0.5).eval()
res = []
with torch.no_grad():
    for i in range(0, len(F), 8):
        batch = [torch.from_numpy(f.copy()).permute(2, 0, 1).float() / 255 for f in F[i:i + 8]]
        for j, d in enumerate(m(batch)):
            ppl = [[round(float(v) * k) for v in b] + [round(float(sc), 2)]
                   for b, l, sc in zip(d["boxes"], d["labels"], d["scores"]) if int(l) == 1]
            res.append({"t": round((i + j) / fps, 3), "people": ppl})
        print(f"{i + len(batch)}/{len(F)}", end="\r", flush=True)
json.dump({"fps": fps, "w": w, "h": h, "frames": res}, open(out, "w"), indent=0)
print("\nframes", len(res), "->", out)
