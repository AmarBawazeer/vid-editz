"""Reel 0554: the zero-pause cut. Speech runs from the 10 ms envelope (work/env.npy, > -40 dB), every pause >= 0.23 s removed,
2 frames of air left each side; the fluffed take 48.96-54.58 s is dropped (he restarts the same line at 59.5 s).
Writes work/plan.json (source frames @30 of the CFR copy) + prints the record frames and the cuts."""
import json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
db = np.load(os.path.join(HERE, "env.npy")); q = db > -40
runs, i = [], 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        runs.append([i / 100, j / 100]); i = j
    else: i += 1
m = [runs[0]]
for a, b in runs[1:]:
    if a - m[-1][1] < 0.23: m[-1][1] = b
    else: m.append([a, b])
m = [x for x in m if x[1] - x[0] >= 0.08 and not (48.5 < x[0] < 55)]       # drop the fluffed take
AIR, TAIL = 2, 12
# framing per piece: (zoom at start, zoom at end). Wide ~1.27 (frames the second man at the right edge out), punch ~1.46.
Z = [(1.27, 1.32), (1.27, 1.34), (1.46, 1.52), (1.28, 1.32), (1.27, 1.34), (1.46, 1.52), (1.27, 1.33), (1.46, 1.50),
     (1.27, 1.32), (1.27, 1.33), (1.46, 1.53), (1.28, 1.32), (1.27, 1.33), (1.46, 1.51), (1.28, 1.36)]
P, rec = [], 0
for k, (a, b) in enumerate(m):
    i0 = math.floor(a * 30) - AIR; i1 = math.ceil(b * 30) + AIR + (TAIL if k == len(m) - 1 else 0)
    if P and i0 - P[-1]["src_out"] <= 4:              # a gap this small is not worth a jump cut: keep the frames
        rec += i1 - P[-1]["src_out"]; P[-1]["src_out"] = i1; continue
    P.append({"name": f"P{len(P) + 1:02d}", "src_in": i0, "src_out": i1, "rec": rec, "z0": Z[len(P)][0], "z1": Z[len(P)][1]}); rec += i1 - i0
json.dump({"fps": 30, "end": rec, "pieces": P}, open(os.path.join(HERE, "plan.json"), "w"), indent=1)
for p in P: print(p["name"], f"src {p['src_in']:5d}-{p['src_out']:5d} ({p['src_in'] / 30:6.2f}-{p['src_out'] / 30:6.2f}s) rec {p['rec']:5d} n {p['src_out'] - p['src_in']:4d}  z {p['z0']}->{p['z1']}")
print("END", rec, f"{rec / 30:.2f}s", "CUTS", [p["rec"] for p in P[1:]])
