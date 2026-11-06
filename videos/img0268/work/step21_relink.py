"""Step 21: move footage and circle clips on the reel to the H.264 CFR copy, so they no longer depend on hardware HEVC decode."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
print(txt(call("import_media_file", {"paths": [os.path.abspath(W + 'IMG_0268_h264.mp4')]}))[:90])
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
new = next(m["id"] for m in p["media"] if m["name"].startswith("IMG_0268_h264"))
ids = [c["id"] for t in p["tracks"] if t["name"] in ("Footage", "Face circle") for c in t["clips"]]
r = call("clip_update", {"ids": ids, "patch": {"assetId": new}})
print(txt(r)[:200])
print(txt(call("get_clip", {"clip_ids": ["foot_07"]}))[:0], json.loads(txt(call("get_clip", {"clip_ids": ["foot_07"]})))["clips"][0]["assetId"], new)
for i, s in enumerate([14.9, 7.0, 20.2, 26.0]):
    for x in call("get_frame", {"time_seconds": s, "width": 400})["content"]:
        if x["type"] == "image":
            open(f"{W}g_{i}.png", "wb").write(base64.b64decode(x["data"]))
