"""Head track for the helmet graphic: from the u2net alpha crops (x200 y560, 700 px) -> per-frame head top, centre x, width, roll. Smoothed. Writes helmet_track.json."""
import json, os, numpy as np
from PIL import Image
X0, Y0 = 200, 560
d = 'matte/h3/_alpha'; names = sorted(os.listdir(d)); out = []
for n in names:
    a = np.asarray(Image.open(os.path.join(d, n))) > 128
    cols = np.arange(a.shape[1])
    rows = np.where(a[:, 180:520].sum(1) > 12)[0]           # head region columns only
    top = rows[0]
    def span(y):
        r = a[y, 150:560]; xs = cols[150:560][r]
        # keep the run that contains the head centre (largest run)
        if len(xs) == 0: return None
        runs = np.split(xs, np.where(np.diff(xs) > 3)[0] + 1); run = max(runs, key=len)
        return run[0], run[-1]
    l1, r1 = span(top + 60); l2, r2 = span(top + 115)
    out.append({"frame": int(n[:4]), "top": top + Y0, "cx": (l2 + r2) / 2 + X0, "w": (r2 - l2), "cx1": (l1 + r1) / 2 + X0})
T = {k: np.array([o[k] for o in out], float) for k in ("top", "cx", "w", "cx1")}
def smooth(v, k=7):
    p = np.pad(v, k // 2, mode="edge"); return np.convolve(p, np.ones(k) / k, mode="valid")
S = {k: smooth(v) for k, v in T.items()}
roll = smooth(np.degrees(np.arctan2(S["cx1"] - S["cx"], 55)), 9)
res = [{"frame": o["frame"], "top": round(float(S["top"][i]), 1), "cx": round(float(S["cx"][i]), 1), "w": round(float(S["w"][i]), 1), "roll": round(float(roll[i]), 2)} for i, o in enumerate(out)]
json.dump(res, open('helmet_track.json', 'w'), indent=0)
print("top", T["top"].min(), T["top"].max(), "cx", T["cx"].min(), T["cx"].max(), "w", T["w"].min(), T["w"].max(), "roll", roll.min().round(1), roll.max().round(1))
