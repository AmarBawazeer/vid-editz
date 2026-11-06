import base64, json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
pop = next(t["id"] for t in p["tracks"] if t["name"] == "Pop-ups")
assets = {m["name"]: m for m in p["media"]}
cmds = []
for g in plan["gfx"]:
    cmds.append({"command": "clip_add", "input": {"id": "pop_" + g["id"], "trackId": pop, "kind": "video", "start": g["start"], "duration": g["end"] - g["start"],
                                                 "assetId": assets[g["id"]]["id"], "inPoint": 0, "name": g["id"], "mode": "free"}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Place pop-ups"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
print(txt(call("import_subtitles", {"path": os.path.abspath(W + 'IMG_0268_EN.srt'), "replace": True}))[:500])
p = json.loads(txt(call("get_project", {})))
print([(t["name"], len(t["clips"])) for t in p["tracks"]], p["duration_seconds"])
cap = next(t for t in p["tracks"] if t.get("role") == "captions" or t["name"] == "Captions")
print(txt(call("get_clip", {"clip_ids": [cap["clips"][0]["id"]]}))[:1500])
for name, args in [("sheet1", {"count": 16, "from_seconds": 0, "to_seconds": 20}), ("sheet2", {"count": 16, "from_seconds": 20, "to_seconds": 44.8})]:
    for c in call("get_contact_sheet", args)["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
