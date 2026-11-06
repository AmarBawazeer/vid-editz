import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
print("settings", p["settings"], p["duration_frames"])
for t in p["tracks"]:
    if t["kind"] == "audio" and t["name"] not in ("Voice",):
        print(t["name"], [(c["id"], c["name"], c["start"], c["end"]) for c in t["clips"]])
cap = next(t for t in p["tracks"] if t["name"] == "Captions")
print(json.dumps(json.loads(txt(call("get_clip", {"clip_ids": [cap["clips"][0]["id"]]})))["clips"][0]["text"]))
for name, a, b in [("c_gap", 15.8, 17.75), ("c_fill", 33.0, 34.3), ("c_end", 37.6, 39.4)]:
    for c in call("get_contact_sheet", {"count": 6, "from_seconds": a, "to_seconds": b})["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
r = call("get_media_frames", {"asset_id": next(m["id"] for m in p["media"] if "plane_wing" in m["name"]), "times_seconds": [3.0, 3.5, 4.0], "width": 900})
for c in r["content"]:
    if c["type"] == "image":
        open(W + "c_plane.png", "wb").write(base64.b64decode(c["data"]))
