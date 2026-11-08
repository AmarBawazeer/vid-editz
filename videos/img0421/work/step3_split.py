"""Step 3: split screen while both men are in frame (source 31.7-59.5 s).
Top panel (Split A) = the host (right head in the source), bottom panel (Split B) = Abdullah (left head).
Each panel is a copy of the footage scaled up and keyframed to follow its head (heads.json, 3 fps keypoints).
Split A is cropped at the seam (crop is clip-space, so its y stays fixed per piece and only x is keyframed);
Split B fills the frame under it and follows in x and y. A gold hairline (Divider) grows from the centre on the seam.
Captions inside the split move to the seam."""
import json, sys
import numpy as np
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0421/work')
from lumen_call import call, rpc
from tl import P

W = 'videos/img0421/work/'
A = json.load(open(W + 'ids.json'))['assets']
H = json.load(open(W + 'heads.json'))
S0, S1 = 31.7, 59.5
K = 0.6667                                     # proxy px (1620 wide) -> fit-space px at scale 1
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
assert p["timeline"]["name"] == "Felix Reel IMG_0421"
T = {t["name"]: t["id"] for t in p["tracks"]}
tracks = {t["name"]: t for t in p["tracks"]}
old = [c["id"] for n in ("Split A", "Split B", "Divider") for c in tracks[n]["clips"]]
if old:
    print(txt(call("batch_edit", {"commands": [{"command": "clip_delete", "input": {"ids": old, "ripple": False}}], "label": "remove old split"}))[:120])

# ---- head tracks: host = rightmost head, Abdullah = leftmost (ignore the foreground man: low in frame, y > 2100)
samples = []
for f in H["frames"]:
    hs = [h for h in f["heads"] if h["y"] < 2100 and h["r"] > 50 and h["s"] >= 0.9]
    if len(hs) >= 2 and hs[-1]["x"] - hs[0]["x"] > 400:
        samples.append((f["t"], hs[-1], hs[0]))


def track(t0, t1, who):
    """smoothed (t, x, y, r) of one head inside [t0, t1] (proxy px)"""
    S = [(t, h if who == "host" else g) for t, h, g in samples if t0 - 0.4 <= t <= t1 + 0.4]
    ts = np.array([s[0] for s in S]); xs = np.array([s[1]["x"] for s in S], float)
    ys = np.array([s[1]["y"] for s in S], float); rs = np.array([s[1]["r"] for s in S], float)
    if len(ts) >= 3:
        k = np.ones(3) / 3
        pad = lambda a: np.convolve(np.r_[a[0], a, a[-1]], k, "valid")
        xs, ys = pad(xs), pad(ys)
    return ts, xs, ys, rs


TGT = {"host": (600, 545), "abd": (470, 960 + 500)}     # head centre on screen: host faces left, Abdullah faces right
R_SCREEN = {"host": 118, "abd": 170}                     # head size on screen (Abdullah closer, so the host leaves his panel)


def X_for(fx, s, tx):
    X = tx - 540 - (fx - 540) * s
    return float(np.clip(X, 540 - 540 * s, 540 * s - 540))


def Y_for(fy, s, ty, top, bottom):
    Y = ty - 960 - (fy - 960) * s
    lo, hi = bottom - 960 - 960 * s, top - 960 + 960 * s   # the source must cover the panel
    return float(np.clip(Y, lo, hi))


cmds, kfs, segs = [], [], []
pos = 0
for n, pc in enumerate(P, 1):
    a, b = pc["src_in"] / 30, pc["src_out"] / 30
    L = pc["src_out"] - pc["src_in"]
    lo, hi = max(a, S0), min(b, S1)
    if hi - lo > 0.3:
        start = pos + round((lo - a) * 30); dur = round((hi - lo) * 30); inp = round(lo * 30)
        segs.append((start, dur))
        alt = 1.0 if n % 2 else 1.07                       # each cut reframes a little
        for who, track_id, cid in [("host", T["Split A"], f"splA_{n:02}"), ("abd", T["Split B"], f"splB_{n:02}")]:
            ts, xs, ys, rs = track(lo, hi, who)
            s = round(float(R_SCREEN[who] / (np.median(rs) * K)) * alt, 3)
            tx, ty = TGT[who]
            frames = list(range(0, dur, 9)) + [dur - 1]
            xk = [X_for(np.interp(lo + f / 30, ts, xs) * K, s, tx) for f in frames]
            if who == "host":
                Ys = Y_for(np.median(ys) * K, s, ty, 0, 960)
                yk = [Ys] * len(frames)
                seam_fy = 960 - Ys / s                       # fit-space y of the seam inside the clip
                crop = {"left": 0, "right": 0, "top": 0, "bottom": round(1 - seam_fy / 1920, 4), "radius": 0}
            else:
                yk = [Y_for(np.interp(lo + f / 30, ts, ys) * K, s, ty, 960, 1920) for f in frames]
                crop = None
            patch = {"transform": {"x": round(xk[0]), "y": round(yk[0]), "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0},
                     "audio": {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False},
                     "color": {"contrast": 6, "saturation": 8, "temperature": 3}}
            if crop:
                patch["crop"] = crop
            cmds.append({"command": "clip_add", "input": {"id": cid, "trackId": track_id, "kind": "video", "start": start, "duration": dur,
                                                          "assetId": A["IMG_0421_clean.mp4"], "inPoint": inp, "name": ("Split host " if who == "host" else "Split Abdullah ") + f"{n:02}",
                                                          "patch": patch, "mode": "free"}})
            for f, x, y in zip(frames, xk, yk):
                kfs.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "x", "frame": f, "value": round(x), "easing": "linear"}})
                if who == "abd":
                    kfs.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "y", "frame": f, "value": round(y), "easing": "linear"}})
    pos += L

first, last = segs[0][0], segs[-1][0] + segs[-1][1]
# split panels fade in over the full frame at the start and out at the end
cmds.append({"command": "clip_update", "input": {"ids": [c["input"]["id"] for c in cmds if c["input"]["start"] == first], "patch": {"animation": {"in": {"preset": "fade", "duration": 6}}}}})
cmds.append({"command": "clip_update", "input": {"ids": [c["input"]["id"] for c in cmds if c["command"] == "clip_add" and c["input"]["start"] + c["input"]["duration"] == last],
                                                 "patch": {"animation": {"out": {"preset": "fade", "duration": 6}}}}})
cmds.append({"command": "clip_add", "input": {"id": "divider", "trackId": T["Divider"], "kind": "image", "start": first, "duration": last - first,
                                              "assetId": A["split_divider.png"], "inPoint": 0, "name": "Split divider", "mode": "free",
                                              "patch": {"animation": {"out": {"preset": "fade", "duration": 6}}}}})
kfs += [{"command": "keyframe_set", "input": {"clipId": "divider", "prop": "scale", "frame": 0, "value": 0.02, "easing": "expo-out"}},
        {"command": "keyframe_set", "input": {"clipId": "divider", "prop": "scale", "frame": 14, "value": 1, "easing": "linear"}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "IMG_0421 split screen"})))
print({k: r[k] for k in r if k != "results"}, [x for x in r.get("results", []) if not x.get("ok")][:3])
r = json.loads(txt(call("batch_edit", {"commands": kfs, "label": "IMG_0421 split tracking"})))
print({k: r[k] for k in r if k != "results"}, len(kfs), "keyframes")

# captions inside the split sit on the seam
caps = [c for c in tracks["Captions"]["clips"] if c["start"] >= first - 2 and c["start"] < last]
call("clip_update", {"ids": [c["id"] for c in caps], "patch": {"transform": {"x": 0, "y": 0, "scale": 1, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}}})
print("split", first, last, round(first / 30, 2), round(last / 30, 2), "segments", len(segs), "captions moved", len(caps))
json.dump({"first": first, "last": last, "segs": segs}, open(W + 'split.json', 'w'))
