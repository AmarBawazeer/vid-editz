"""Step 10: the development stretch gets the client's own site footage instead of stock (Paving, Interchange)."""
import base64, json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0332":
    sys.exit("wrong timeline open")
have = {m["name"] for m in p["media"]}
todo = [os.path.abspath(b["file"]) for b in plan["broll"] if os.path.splitext(os.path.basename(b["file"]))[0] not in have and os.path.basename(b["file"]) not in have]
if todo:
    print(txt(call("import_media_file", {"paths": todo}))[:100])
p = json.loads(txt(call("get_project", {})))
media = {os.path.basename(m.get("path", "")): m["id"] for m in p["media"] if m.get("path")}
br = next(t for t in p["tracks"] if t["name"] == "B-roll")
old = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in br["clips"]]})))["clips"] if br["clips"] else []
cmds = [{"command": "clip_delete", "input": {"ids": [c["id"] for c in old], "ripple": False}}] if old else []
stock = [c["assetId"] for c in old if "pexels" in c.get("name", "").lower() or c.get("name") in ("Paving", "Interchange")]
if stock:
    cmds.append({"command": "asset_remove", "input": {"ids": stock}})
for b in plan["broll"]:
    cmds.append({"command": "clip_add", "input": {"id": "br_" + b["id"], "trackId": br["id"], "kind": "video", "start": b["start"], "duration": b["end"] - b["start"],
                                                 "assetId": media[os.path.basename(b["file"])], "inPoint": b["in"], "name": b["id"], "mode": "free"}})
cmds.append({"command": "clip_setTransition", "input": {"id": "br_SitePillar", "transition": {"kind": "blur", "duration": 4, "align": "center"}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Site footage for the development lines"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
print("cut | top picture before / at")
for f in (338, 379, 441):
    tops = []
    for fr in (f - 1, f):
        c = json.loads(txt(call("get_clips_at", {"frame": fr})))["clips"]
        v = [x for x in c if x.get("kind") == "video" and x["track"] in ("B-roll", "Footage")]
        tops.append(v[0]["name"] if v else "?")
    print(f, tops)
for s in (11.5, 12.3, 13.2, 13.6, 14.3):
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}s_{s}.png", "wb").write(base64.b64decode(x["data"]))
print(txt(call("save_project", {}))[:100])
