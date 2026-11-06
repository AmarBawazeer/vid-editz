"""Step 22: replace footage and circle clips with identical clips on the H.264 asset (keeps keyframes, transitions, masks)."""
import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
new = next(m["id"] for m in p["media"] if m["name"].startswith("IMG_0268_h264"))
cmds = []
for name in ("Footage", "Face circle"):
    t = next(x for x in p["tracks"] if x["name"] == name)
    ids = [c["id"] for c in t["clips"]]
    full = json.loads(txt(call("get_clip", {"clip_ids": ids})))["clips"]
    for c in full:
        c["assetId"] = new
        for k in ("track", "start_seconds", "end_seconds", "duration_seconds", "source_in_seconds", "source_out_seconds", "asset"):
            c.pop(k, None)
    cmds.append({"command": "clip_delete", "input": {"ids": ids, "ripple": False}})
    cmds.append({"command": "clip_paste", "input": {"clips": full, "at": min(c["start"] for c in full), "trackId": t["id"], "mode": "free"}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Footage on H.264 copy"})))
print(r["applied"], r["failed"], str([x for x in r["results"] if not x.get("ok")])[:400])
p = json.loads(txt(call("get_project", {})))
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
foot = next(t for t in p["tracks"] if t["name"] == "Footage")["clips"]
print([(c["start"], c["end"]) for c in foot][:6])
one = json.loads(txt(call("get_clip", {"clip_ids": [foot[3]["id"]]})))["clips"][0]
print(one["assetId"] == new, one["inPoint"], one["transitionIn"], list(one["keyframes"]), one["audio"]["volume"])
for i, s in enumerate([14.9, 7.0, 20.2, 26.0, 8.7, 10.4, 29.4, 35.5]):
    for x in call("get_frame", {"time_seconds": s, "width": 300})["content"]:
        if x["type"] == "image":
            open(f"{W}h_{i}.png", "wb").write(base64.b64decode(x["data"]))
