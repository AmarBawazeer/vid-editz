"""Step 1: new timeline "Felix Reel IMG_0421" next to the user's Main timeline (left untouched), import media, make tracks."""
import json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0421/work/'
NAME = "Felix Reel IMG_0421"
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
ab = lambda p: os.path.abspath(p)

p = json.loads(txt(call("get_project", {})))
if not any(m.get("name") == "IMG_0421" for m in p["media"]):
    sys.exit("unexpected project open: " + p["name"])
if p.get("playing"):
    call("playback", {"action": "pause"})
tls = txt(call("list_timelines", {}))
if NAME in tls:
    sys.exit("timeline exists already: " + tls[:300])
print(txt(call("sequence_create", {"id": "seq_img0421", "name": NAME, "settings": {"width": 1080, "height": 1920, "fps": 30}, "open": True}))[:200])

files = [W + 'IMG_0421_clean.mp4', W + 'logo_shadow.png', W + 'split_divider.png', 'assets/brand/Felix End Card.mp4',
         'assets/reels_safe_zone_1080x1920.png', 'assets/stock/sfx/whoosh_mixkit-1491.mp3', 'assets/stock/sfx/whoosh_mixkit-1485.mp3']
print(txt(call("import_media_file", {"paths": [ab(f) for f in files]}))[:300])

p = json.loads(txt(call("get_project", {})))
print("open:", p["timeline"], [(t["name"], t["kind"], t["id"]) for t in p["tracks"]])
ids = {os.path.basename(m["path"]): m["id"] for m in p["media"] if m.get("path")}
json.dump({"assets": ids, "dur": {m["id"]: m.get("duration_seconds") for m in p["media"]}}, open(W + 'ids.json', 'w'), indent=1)
print(ids)
