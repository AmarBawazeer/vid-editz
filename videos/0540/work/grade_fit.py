"""Reel 0540: measure the user's grade (their Adjustment Clip) WITHOUT touching Resolve. Pairs frames of the last check render
(work/resolve_check_v5.mp4: graded, with graphics) with the same frames of the ungraded Camera clips, on the picture area that has
no graphics (below the pop-up band, away from the logo), and fits a cubic RGB polynomial graded = f(ungraded) by least squares.
Writes work/grade_fit.npy (20x3 coefficients) for cover.py. Run from the repo root: python -X utf8 videos/0540/work/grade_fit.py"""
import itertools, subprocess, numpy as np
R = "videos/0540"; W, H = 135, 240
PAIRS = [("cam_P01_v2.mov", 0, range(112, 136, 3)), ("cam_P02_v2.mov", 137, range(140, 205, 4)), ("cam_P03_v2.mov", 213, range(300, 360, 4))]   # clip, its timeline start, timeline frames


def grab(path, frame):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{frame / 30:.4f}", "-i", path, "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=area",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float64) / 255


def feats(x):
    r, g, b = x[:, 0], x[:, 1], x[:, 2]
    return np.stack([r ** i * g ** j * b ** k for i, j, k in itertools.product(range(4), repeat=3) if i + j + k <= 3], 1)


X, Y = [], []
for clip, start, frames in PAIRS:
    for f in frames:
        a = grab(f"{R}/renders/cam/{clip}", f - start); b = grab(f"{R}/work/resolve_check_v5.mp4", f)
        a, b = a[82:232], b[82:232]                              # y 656-1856: under the pop-ups and the logo
        c = np.corrcoef(a.mean(2).ravel(), b.mean(2).ravel())[0, 1]
        print(clip, f, "corr", round(c, 4))
        if c > 0.97:                                             # same picture (the user's trims did not move this frame)
            X.append(a.reshape(-1, 3)); Y.append(b.reshape(-1, 3))
X, Y = np.vstack(X), np.vstack(Y)
C, *_ = np.linalg.lstsq(feats(X), Y, rcond=None)
err = feats(X) @ C - Y
print("pixels", len(X), "| mean shift per channel (graded - raw, 0-255):", ((Y - X).mean(0) * 255).round(1),
      "| fit RMS error (0-255):", (np.sqrt((err ** 2).mean(0)) * 255).round(2))
np.save(f"{R}/work/grade_fit.npy", C)
