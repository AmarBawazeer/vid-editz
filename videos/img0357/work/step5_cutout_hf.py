"""Text-behind cutout as a HyperFrames composition: Lumen 1.6.2 drops VP9 alpha on import (transparent area renders black),
but HyperFrames renders keep alpha. Each matte frame (crop x200 y560 700x700) is an alpha WebP shown for exactly one frame.
Replaces the WebM cutout clips (same start/duration, transform + keyframes + grade copied from the footage clip)."""
import base64, io, json, os, sys, time
sys.path.insert(0, 'scripts')
from PIL import Image
from lumen_call import call, rpc

W = 'videos/img0357/work/'
X, Y, S = 200, 560, 700
txt = lambda r: r["content"][0]["text"]


def html(folder, first, n):
    imgs = []
    for k in range(n):
        im = Image.open(f"{W}matte/{folder}/{first + k:04d}.png").crop((X, Y, X + S, Y + S))
        b = io.BytesIO(); im.save(b, "WEBP", quality=92, alpha_quality=100, method=2)
        imgs.append(base64.b64encode(b.getvalue()).decode())
    tags = "".join(f'<img id="f{k}" src="data:image/webp;base64,{d}">' for k, d in enumerate(imgs))
    js = "".join(f'tl.set("#f{k}",{{visibility:"visible"}},{k / 30:.4f});tl.set("#f{k}",{{visibility:"hidden"}},{(k + 1) / 30:.4f});' for k in range(n))
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>* {{ margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }} .clip {{ position: absolute; inset: 0; visibility: hidden; }}
img {{ position: absolute; left: {X}px; top: {Y}px; width: {S}px; height: {S}px; visibility: hidden; }}</style></head><body>
<div class="clip" data-start="0" data-duration="{n / 30:.4f}" data-track-index="0">{tags}</div>
<script>const tl = gsap.timeline({{ paused: true }});{js}tl.set({{}}, {{}}, {n / 30:.4f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


if __name__ == "__main__":
    rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
    p = json.loads(txt(call("get_project", {})))
    if p["timeline"]["name"] != "Felix Reel IMG_0357":
        sys.exit("wrong timeline open")
    T = {t["name"]: t["id"] for t in p["tracks"]}
    for cid, folder, first, n in [("c57_CLARITY", "i1", 107, 75), ("c57_COMMON", "i2", 704, 51)]:
        old = json.loads(txt(call("get_clip", {"clip_ids": [cid]})))["clips"][0]
        h = html(folder, first, n)
        os.makedirs('videos/img0357/popups/cutouts', exist_ok=True)
        open(f'videos/img0357/popups/cutouts/{cid}.html', 'w', encoding='utf-8').write(h)
        print(cid, len(h) // 1024, "KB", flush=True)
        r = json.loads(txt(call("render_hyperframes_html", {"html": h, "name": "Cutout " + cid[4:], "duration_seconds": round(n / 30, 4), "place": False, "wait_seconds": 15})))
        while str(r.get("status")) not in ("done", "completed", "error", "failed"):
            r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
        print(str(r)[:200], flush=True)
        new = cid + "_hf"
        call("clip_add", {"id": new, "trackId": T["Cutout"], "kind": "video", "start": old["start"], "duration": old["duration"], "assetId": r["asset_ids"][0],
                          "inPoint": 0, "name": old["name"], "mode": "free"})
        src = next(c["id"] for t in p["tracks"] if t["name"] == "Footage" for c in t["clips"] if c["start"] == old["start"])
        print(txt(call("clip_copyAttributes", {"fromId": src, "ids": [new], "include": ["transform", "color"]}))[:80])
        print(txt(call("clip_delete", {"ids": [cid], "ripple": False}))[:80])
