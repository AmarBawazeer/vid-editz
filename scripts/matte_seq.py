"""Per-frame person matte for text-behind (Lumen 1.6.2's own matte breaks up on grey hair against wood).
matte_seq.py <frames_dir> <out_dir> <x y w h crop> [model]  -> out_dir/NNNN.png = RGBA cutout (full frame, alpha 0 outside the crop).
BiRefNet portrait on a tight head/shoulder crop, 3-frame temporal smoothing of the alpha, slight choke.
Run with the signed Python (Smart App Control blocks the uv build):
PYTHONPATH=~/.cache/video-editor/rembg-venv/Lib/site-packages ~/AppData/Local/Programs/Python/Python312/python.exe -X utf8 scripts/matte_seq.py ..."""
import os, sys, time
import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove
src, out = sys.argv[1], sys.argv[2]
x, y, w, h = map(int, sys.argv[3:7])
model = sys.argv[7] if len(sys.argv) > 7 else "birefnet-portrait"
os.makedirs(out, exist_ok=True)
names = sorted(n for n in os.listdir(src) if n.endswith(".png"))
ses = new_session(model, providers=os.environ.get("ORT_PROV", "CPUExecutionProvider").split(","))
raw = os.path.join(out, "_alpha"); os.makedirs(raw, exist_ok=True)
t0 = time.time()
for i, n in enumerate(names):
    p = os.path.join(raw, n)
    if os.path.exists(p):
        continue
    im = Image.open(os.path.join(src, n)).convert("RGB").crop((x, y, x + w, y + h))
    a = remove(im, session=ses, only_mask=True, post_process_mask=False)
    a.save(p)
    print(i, n, round(time.time() - t0, 1), flush=True)
A = [np.asarray(Image.open(os.path.join(raw, n)), np.float32) for n in names]
for i, n in enumerate(names):
    k = [A[max(i - 1, 0)], A[i], A[min(i + 1, len(A) - 1)]]
    a = (k[0] * .25 + k[1] * .5 + k[2] * .25)
    a = np.clip((a - 20) * 255 / 215, 0, 255).astype(np.uint8)          # choke the faint halo
    am = Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    full = Image.open(os.path.join(src, n)).convert("RGB")
    alpha = Image.new("L", full.size, 0); alpha.paste(am, (x, y))
    full.putalpha(alpha); full.save(os.path.join(out, n))
print("done", len(names), "frames", round(time.time() - t0, 1), "s")
