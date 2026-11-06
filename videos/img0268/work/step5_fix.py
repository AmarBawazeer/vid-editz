"""Step 5: swap re-rendered pop-ups, swap the plane clip, restyle captions, fix SFX, tidy tracks. Argument: new plane file."""
import base64, json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
plane_file = sys.argv[1]
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
print(txt(call("import_media_file", {"paths": [os.path.abspath(plane_file)]}))[:120])
p = json.loads(txt(call("get_project", {})))
tracks = {t["name"]: t for t in p["tracks"]}
media = p["media"]
last = lambda name: [m for m in media if m["name"] == name][-1]["id"]
first = lambda name: [m for m in media if m["name"] == name][0]["id"]
cmds = []
for gid in ("P1_TwoThings", "P5_FillGap"):
    g = next(x for x in plan["gfx"] if x["id"] == gid)
    cmds.append({"command": "clip_delete", "input": {"ids": ["pop_" + gid], "ripple": False}})
    cmds.append({"command": "clip_add", "input": {"id": "pop2_" + gid, "trackId": tracks["Pop-ups"]["id"], "kind": "video", "start": g["start"], "duration": g["end"] - g["start"],
                                                 "assetId": last(gid), "inPoint": 0, "name": gid, "mode": "free"}})
    cmds.append({"command": "asset_remove", "input": {"ids": [first(gid)]}})
pl = next(b for b in plan["broll"] if b["id"] == "Plane")
new = next(m for m in media if m["name"] == os.path.splitext(os.path.basename(plane_file))[0] or m["name"] == os.path.basename(plane_file))
old = next(m for m in media if "plane_wing_landing" in m["name"])
cmds.append({"command": "clip_delete", "input": {"ids": ["br_Plane"], "ripple": False}})
cmds.append({"command": "clip_add", "input": {"id": "br_Plane2", "trackId": tracks["B-roll"]["id"], "kind": "video", "start": pl["start"], "duration": pl["end"] - pl["start"],
                                             "assetId": new["id"], "inPoint": 30, "name": "Plane", "mode": "free"}})
cmds.append({"command": "asset_remove", "input": {"ids": [old["id"]]}})
cmds.append({"command": "clip_delete", "input": {"ids": ["sfx_08"], "ripple": False}})
cmds.append({"command": "clip_trim", "input": {"id": "sfx_12", "edge": "end", "frame": 1250, "ripple": False}})
caps = tracks["Captions"]["clips"]
info = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in caps]})))["clips"]
for c in info:
    t = dict(c["text"])
    t.update({"font": "archivo", "size": 62, "weight": 800, "color": "#ffffff", "background": "transparent", "shadow": 0.25, "outline": {"color": "#0b0b0b", "width": 0.13}})
    tr = dict(c["transform"]); tr["y"] = 235
    cmds.append({"command": "clip_update", "input": {"ids": [c["id"]], "patch": {"text": t, "transform": tr}}})
cmds.append({"command": "track_remove", "input": {"id": tracks["Titles"]["id"]}})
cmds.append({"command": "track_move", "input": {"id": "trk_safe", "index": 0}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Fix pop-ups, plane, captions, SFX"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
p = json.loads(txt(call("get_project", {})))
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
print(txt(call("analyze_audio", {"per_track": True}))[:1800])
for name, a, b, n in [("f_a", 3.2, 5.9, 4), ("f_b", 8, 13, 4), ("f_c", 29.6, 34.3, 4)]:
    for c in call("get_contact_sheet", {"count": n, "from_seconds": a, "to_seconds": b})["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
