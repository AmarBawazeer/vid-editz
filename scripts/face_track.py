"""Track the presenter's head from a cutout's alpha (hyperframes remove-background .mov) for the face-circle layer:
the head = the top of the silhouette. Writes a JS file the kit loads: window.FACE = {fps, x:[...], y:[...], r:[...]}
(head centre and radius in 1080x1920 frame pixels, one entry per frame, smoothed so the circle doesn't jitter).
$VPY -X utf8 scripts/face_track.py <cutout.mov> <videos/<reel>/face.js>"""
import json, subprocess, sys
import numpy as np

src, out = sys.argv[1], sys.argv[2]
W, H, S = 270, 480, 4                                    # analyse at quarter size
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"alphaextract,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, H, W) > 128
xs, ys, rs = [], [], []
last = (W / 2, H * 0.35, 40)
for m in a:
    rows = np.where(m.sum(1) > 4)[0]
    if len(rows) == 0:
        xs.append(last[0]); ys.append(last[1]); rs.append(last[2]); continue
    top = rows[0]
    # follow only the run of pixels connected to the crown: a chair back or desk level with the head (seated shots)
    # is a separate run in the same rows and must not widen the head
    c = int(np.where(m[top])[0].mean())
    widths, centres = [], []
    for row in m[top: top + 40]:                         # ~160 px of the frame: the skull, above the shoulders
        if not row[c]:
            break
        a = c
        while a > 0 and row[a - 1]: a -= 1
        b = c
        while b < W - 1 and row[b + 1]: b += 1
        if widths and b - a + 1 > 1.6 * max(widths) and len(widths) > 8:
            break                                        # the run merged into the shoulders / chair: the head ends here
        widths.append(b - a + 1); centres.append((a + b) / 2); c = int((a + b) / 2)
    width = max(widths) if widths else 30
    r = max(width * 0.62, 20)                            # head half-width plus room for the chin and hair
    cx = np.mean(centres) if centres else last[0]
    cy = top + r * 1.05                                  # eyes/nose sit about one radius below the crown
    last = (cx, cy, r)
    xs.append(cx); ys.append(cy); rs.append(r)


def smooth(v, k=15):
    v = np.asarray(v, float)
    pad = np.pad(v, k // 2, mode="edge")
    return np.convolve(pad, np.ones(k) / k, mode="valid")


res = {"fps": 30, "x": [round(float(v) * S, 1) for v in smooth(xs)], "y": [round(float(v) * S, 1) for v in smooth(ys)],
       "r": [round(float(v) * S, 1) for v in smooth(rs, 31)]}
open(out, "w").write("window.FACE = " + json.dumps(res, separators=(",", ":")) + ";\n")
print(f"{len(xs)} frames; head x {min(res['x']):.0f}-{max(res['x']):.0f}, y {min(res['y']):.0f}-{max(res['y']):.0f}, r {min(res['r']):.0f}-{max(res['r']):.0f} -> {out}")
