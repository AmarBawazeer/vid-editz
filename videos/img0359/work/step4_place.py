"""Step 4: place pop-ups (replacing any older clip of the same id, and removing its asset). No SRT: every line has a pop-up."""
import json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0359/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
pops = json.load(open(W + 'popups.json'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0359":
    sys.exit("wrong timeline open")
tracks = {t["name"]: t for t in p["tracks"]}
cmds = []
pc = [c["id"] for c in tracks["Pop-ups"]["clips"]]
existing = {c["id"]: c for c in (json.loads(txt(call("get_clip", {"clip_ids": pc})))["clips"] if pc else [])}
for g in plan["gfx"]:
    if len(sys.argv) > 1 and g["id"] not in sys.argv[1:]:
        continue
    old = [c for c in existing.values() if c.get("name") == g["id"]]
    if any(c["assetId"] == pops[g["id"]] for c in old):
        continue
    for c in old:
        cmds.append({"command": "clip_delete", "input": {"ids": [c["id"]], "ripple": False}})
        cmds.append({"command": "asset_remove", "input": {"ids": [c["assetId"]]}})
    end = min(g["end"], plan["outro_at"])
    cmds.append({"command": "clip_add", "input": {"id": f"pop_{g['id']}_v{len(old) + 1}", "trackId": tracks["Pop-ups"]["id"], "kind": "video", "start": g["start"],
                                                 "duration": end - g["start"], "assetId": pops[g["id"]], "inPoint": 0, "name": g["id"], "mode": "free"}})
if "Titles" in tracks and not tracks["Titles"]["clips"]:
    cmds.append({"command": "track_remove", "input": {"id": tracks["Titles"]["id"]}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Place pop-ups"})))
print("pop-ups", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
p = json.loads(txt(call("get_project", {})))
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
