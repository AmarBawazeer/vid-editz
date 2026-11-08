"""Reel 0439 B-roll v2: real Mission Chabutra night-patrol footage (youtube vUfOrdbPUHo; NOT credited anywhere: user,
2026-11-08 "we are blurring their faces so we don't have to mention their tag").
v1 cropped the 16:9 news footage to 9:16 (1.8x blow-up) and the user found it "too zoomed in". v2 shows the footage
WHOLE: a 16:9 window (x 0-1555, cropping off the channel logo at x 1565-1785) fitted to 1080 px wide in the middle of
the frame (y 656-1264, only a gentle 1.03 -> 1.0 settle), over a blurred, darkened copy of itself that fills the 9:16
frame. The faint 'MEGA9 tv' watermark (x 365-585, y 600-645) is inpainted out with a static mask.
Faces: only the MAIN SUBJECTS are blurred (user: "the blur is going out of control"): YuNet detections scoring >= MINSCORE
(walls, posters, shoulders and headlights score 0.55-0.74), MINW-MAXW px wide, seen in >= PERSIST of the surrounding 11 frames,
tight feathered ellipses. Tiny background figures
and false hits on walls get nothing. Manual keyframed boxes cover main-subject heads the detector misses.
8 f alpha dissolves in/out; a jump cut sits inside a clip's fully opaque stretch (>= 6 f margin each side).
usage: python -X utf8 make_broll.py [name ...] [--check] [--debug]   (--debug draws the ellipses instead of blurring)"""
import subprocess, sys
from pathlib import Path
import cv2
import numpy as np

R = Path(__file__).resolve().parents[1]; ROOT = R.parents[1]; OUT = R / "broll"
SRC = ROOT / "assets/stock/video/chabutra_dl/viral_chabutra_vUfOrdbPUHo.mp4"
MODEL = str(ROOT / "assets/models/face_detection_yunet_2023mar.onnx")
D, W, H = 8, 1080, 1920
VER = 3
CX0, CY0, CW, CH = 0, 102, 1555, 875               # 16:9 window that leaves the channel logo out
FG_H = round(W * CH / CW); FG_Y = (H - FG_H) // 2    # 608 px tall, y 656-1264
WM = (360, 592, 596, 650)                           # x0, x1, y0, y1 around the faint watermark text
MINW, MAXW, PERSIST, HOLD, MINSCORE = 26, 175, 5, 3, 0.75
CUTS = [160, 311, 381, 491, 643, 745]
# name, [(src start s, frames)], rin, fade in, fade out
clips = [
    ("c1_chase_lathi", [(76.40, 54), (12.60, 58)], 70, True, True),
    ("c2_held_on_road", [(45.30, 105)], 367, True, True),
    ("c3_group_steps", [(86.95, 38)], 627, True, True),
]
# main-subject heads the detector drops for a few frames: clip -> tracks of (frame, src centre x, y, face width)
MANUAL = {"c1_chase_lathi": [
    [(0, 133, 688, 34), (4, 76, 733, 49), (8, 110, 704, 55), (12, 236, 657, 56), (16, 408, 614, 52), (20, 540, 605, 48),
     (24, 660, 598, 43), (28, 720, 602, 40), (32, 767, 572, 37), (36, 831, 532, 35), (40, 938, 530, 34), (44, 971, 514, 30),
     (48, 988, 514, 28), (53, 995, 514, 27)],                                                   # runner in the light kurta
    [(0, 684, 732, 43), (4, 890, 654, 54), (8, 922, 616, 51), (12, 1013, 566, 46), (16, 1139, 565, 42), (20, 1205, 555, 38),
     (28, 1244, 514, 32), (40, 1373, 510, 36), (48, 1396, 530, 36), (53, 1400, 530, 34)]],     # runner in maroon
    "c2_held_on_road": [   # the two held youths after the camera whip (the detector loses them at 69-71 and 97-104)
    [(66, 188, 308, 66), (67, 188, 309, 66), (68, 194, 316, 66), (69, 215, 320, 64), (70, 240, 325, 62), (72, 294, 342, 58), (75, 325, 344, 54), (78, 346, 340, 56), (84, 395, 330, 58), (87, 413, 328, 58),
     (90, 422, 327, 60), (93, 439, 333, 62), (96, 461, 336, 62), (99, 491, 344, 62), (104, 540, 352, 64)],      # checked shirt
    [(66, 346, 367, 60), (68, 348, 368, 60), (69, 372, 385, 60), (70, 410, 392, 58), (72, 460, 398, 56), (75, 505, 401, 54), (78, 547, 398, 54), (81, 589, 396, 54), (84, 614, 395, 54),
     (87, 650, 396, 54), (90, 665, 398, 54), (93, 688, 406, 54), (96, 714, 411, 54), (99, 730, 416, 55), (104, 760, 422, 56)]]}  # pink
MAXFACES = 2                                        # each clip has two main subjects: keep the two strongest detections
# frames where auto-detection is ignored: c2 camera whip (headlights read as faces); c3 = only a printed poster face is
# found, the real people there are distant / facing away
NO_AUTO = {"c2_held_on_road": [(66, 72)], "c3_group_steps": [(0, 10 ** 6)]}


def rout(c):
    return c[2] + sum(n for _, n in c[1])


def opaque(c):
    return c[2] + (D if c[3] else 0), rout(c) - (D if c[4] else 0)


def check():
    for cut in CUTS:
        for c in clips:
            if c[2] <= cut < rout(c):
                a, b = opaque(c)
                print(f"cut {cut}: {'OK ' if a + 6 <= cut <= b - 6 else 'BAD'} {c[0]} opaque {a}-{b}")


def src_frames(t0, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(SRC), "-vf", "fps=30", "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, 1080, 1920, 3).copy())


_wm_mask = None


def wm_mask():
    """static mask of the watermark letters: pixels consistently brighter than their surroundings over many frames"""
    global _wm_mask
    if _wm_mask is None:
        x0, x1, y0, y1 = WM
        acc = []
        for t in np.linspace(5, 85, 60):
            f = src_frames(t, 1)[0][y0:y1, x0:x1].astype(np.float32).mean(2)
            acc.append(f - cv2.GaussianBlur(f, (0, 0), 6))
        med = np.median(np.stack(acc), 0)
        m = (med > 6).astype(np.uint8) * 255
        m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=2)
        _wm_mask = np.zeros((1080, 1920), np.uint8); _wm_mask[y0:y1, x0:x1] = m
        print("watermark mask px:", int((m > 0).sum()))
    return _wm_mask


det = cv2.FaceDetectorYN.create(MODEL, "", (320, 320), score_threshold=0.55, nms_threshold=0.3, top_k=50)


def faces(img):
    """face boxes (x, y, w, h) in source px inside the visible window (1.6x upscaled so mid-size faces are found)"""
    sub = cv2.resize(img[CY0:CY0 + CH, CX0:CX0 + CW], None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC)
    det.setInputSize((sub.shape[1], sub.shape[0]))
    _, f = det.detect(sub)
    if f is None:
        return []
    return [(CX0 + b[0] / 1.6, CY0 + b[1] / 1.6, b[2] / 1.6, b[3] / 1.6) for b in sorted(f, key=lambda b: -b[14]) if MINW <= b[2] / 1.6 <= MAXW and b[14] >= MINSCORE][:MAXFACES]


def main_subjects(found, seg_id):
    """keep a detection only if a matching face (centre within 0.8 w) shows up in >= PERSIST of frames i-5..i+5"""
    n = len(found); keep = [[] for _ in range(n)]
    for i in range(n):
        for b in found[i]:
            cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
            hits = sum(any(abs(cx - (o[0] + o[2] / 2)) < .8 * b[2] and abs(cy - (o[1] + o[3] / 2)) < .8 * b[3] for o in found[j])
                       for j in range(max(0, i - 5), min(n, i + 6)) if seg_id[j] == seg_id[i])
            if hits >= PERSIST:
                keep[i].append(b)
    return keep


def manual(name, i):
    out = []
    for track in MANUAL.get(name, []):
        f = [k[0] for k in track]
        if f[0] <= i <= f[-1]:
            x, y, w = (np.interp(i, f, [k[j] for k in track]) for j in (1, 2, 3))
            out.append((x - w / 2, y - w * .6, w, w * 1.2))
    return out


def blur_faces(img, boxes, debug=False):
    if not boxes:
        return img
    if debug:
        k = img.copy()
        for x, y, w, h in boxes:
            cv2.ellipse(k, (int(x + w / 2), int(y + h * .5)), (int(w * .62) + 4, int(h * .78) + 4), 0, 0, 360, (0, 0, 255), 3)
        return k
    out = img.astype(np.float32)
    for x, y, w, h in boxes:
        cx, cy = int(x + w / 2), int(y + h * .5); ax, ay = int(w * .62) + 4, int(h * .78) + 4
        x0, x1, y0, y1 = max(0, cx - ax - 20), min(1920, cx + ax + 20), max(0, cy - ay - 20), min(1080, cy + ay + 20)
        if x1 <= x0 or y1 <= y0:
            continue
        roi = img[y0:y1, x0:x1]
        s = max(2, int(w / 10))                              # strong enough to hide identity, local to the face
        bl = cv2.resize(cv2.GaussianBlur(cv2.resize(roi, ((x1 - x0) // s + 1, (y1 - y0) // s + 1), interpolation=cv2.INTER_AREA), (0, 0), 1.2),
                        (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR).astype(np.float32)
        m = np.zeros((y1 - y0, x1 - x0), np.float32)
        cv2.ellipse(m, (cx - x0, cy - y0), (ax, ay), 0, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), max(2, w / 14))[..., None]
        out[y0:y1, x0:x1] = bl * m + out[y0:y1, x0:x1] * (1 - m)
    return out.astype(np.uint8)


def compose(img, i, n):
    """16:9 window fitted to the frame width over a blurred, darkened fill of itself"""
    win = img[CY0:CY0 + CH, CX0:CX0 + CW]
    z = 1 + 0.03 * (1 - i / n) ** 2                           # gentle settle 1.03 -> 1.0 inside the window
    w_, h_ = CW / z, CH / z; x0, y0 = (CW - w_) / 2, (CH - h_) / 2
    fg = cv2.resize(win[int(y0):int(y0 + h_), int(x0):int(x0 + w_)], (W, FG_H), interpolation=cv2.INTER_AREA)
    bw = CH * W / H                                           # centre strip with 9:16 aspect
    strip = win[:, int((CW - bw) / 2): int((CW + bw) / 2)]
    bg = cv2.GaussianBlur(cv2.resize(strip, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32), (0, 0), 7)
    bg = cv2.GaussianBlur(cv2.resize(bg, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 10) * 0.40
    bg += np.random.default_rng(i).normal(0, 1.6, bg.shape).astype(np.float32)          # fine grain: no banding
    frame = bg
    sh = np.zeros((H, W), np.float32); sh[FG_Y - 6: FG_Y + FG_H + 26, :] = 1   # soft shadow under the window
    sh = cv2.GaussianBlur(sh, (0, 0), 22)[..., None]
    frame = frame * (1 - .5 * sh)
    frame[FG_Y:FG_Y + FG_H] = fg
    return np.clip(frame, 0, 255).astype(np.uint8)


def render(c, debug=False):
    name, segs, rin, fin, fout = c
    frames = [f for t0, n in segs for f in src_frames(t0, n)]
    n = len(frames)
    mask = wm_mask()
    frames = [cv2.inpaint(f, mask, 3, cv2.INPAINT_TELEA) for f in frames]
    seg_id = np.concatenate([[k] * m for k, (_, m) in enumerate(segs)])
    found = main_subjects([faces(f) for f in frames], seg_id)
    found = [[] if any(a <= i < b for a, b in NO_AUTO.get(name, [])) else x for i, x in enumerate(found)]
    print(name, n, "frames, main-subject faces per frame:", [len(x) for x in found])
    out = OUT / f"{name}{'_debug' if debug else ''}_v{VER}.mov"
    vf = []
    if fin: vf.append(f"fade=t=in:s=0:n={D}:alpha=1")
    if fout: vf.append(f"fade=t=out:s={n - D}:n={D}:alpha=1")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
           "-vf", ",".join(["format=yuva444p10le"] + vf), "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i, img in enumerate(frames):
        boxes = [b for j in range(max(0, i - HOLD), min(n, i + HOLD + 1)) if seg_id[j] == seg_id[i] for b in found[j]]
        boxes += manual(name, i)
        p.stdin.write(compose(blur_faces(img, boxes, debug), i, n).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", out.name, "record", rin, "-", rin + n)


if __name__ == "__main__":
    check()
    if "--check" in sys.argv:
        sys.exit()
    names = [a for a in sys.argv[1:] if not a.startswith("--")]
    for c in clips:
        if not names or c[0] in names:
            render(c, "--debug" in sys.argv)
