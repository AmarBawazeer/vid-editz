"""Step 4: place pop-ups (replacing any older clip of the same id), captions from the SRT in the house style, music relinked
to assets/stock. Then frames for review. Usage: step4_place.py [frames only: --look t1 t2 ...]"""
import base64, json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
pops = json.load(open(W + 'popups.json'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]


def frames(times, width=540, tag="look"):
    for t in times:
        for c in call("get_frame", {"time_seconds": t, "width": width})["content"]:
            if c["type"] == "image":
                open(f"{W}{tag}_{t:05.2f}.png", "wb").write(base64.b64decode(c["data"]))


if "--look" in sys.argv:
    frames([float(x) for x in sys.argv[sys.argv.index("--look") + 1:]])
    sys.exit()

p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0332":
    sys.exit("wrong timeline open")
tracks = {t["name"]: t for t in p["tracks"]}
media = {m["id"]: m for m in p["media"]}
cmds = []
pc = [c["id"] for c in tracks["Pop-ups"]["clips"]]
existing = {c["id"]: c for c in (json.loads(txt(call("get_clip", {"clip_ids": pc})))["clips"] if pc else [])}
for g in plan["gfx"]:
    cid = "pop_" + g["id"]
    old = [c for c in existing.values() if c.get("name") == g["id"]]
    for c in old:
        cmds.append({"command": "clip_delete", "input": {"ids": [c["id"]], "ripple": False}})
        if c["assetId"] != pops[g["id"]]:
            cmds.append({"command": "asset_remove", "input": {"ids": [c["assetId"]]}})
    n = len([c for c in old]) + 1
    cmds.append({"command": "clip_add", "input": {"id": f"{cid}_v{n}", "trackId": tracks["Pop-ups"]["id"], "kind": "video", "start": g["start"],
                                                 "duration": g["end"] - g["start"], "assetId": pops[g["id"]], "inPoint": 0, "name": g["id"], "mode": "free"}})
if "Titles" in tracks and not tracks["Titles"]["clips"]:
    cmds.append({"command": "track_remove", "input": {"id": tracks["Titles"]["id"]}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Place pop-ups"})))
print("pop-ups", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])

# music: the scratchpad copy -> the filed stock copy
music = json.loads(txt(call("get_clip", {"clip_ids": [tracks["Music"]["clips"][0]["id"]]})))["clips"][0]
if "scratchpad" in media[music["assetId"]].get("path", "").replace("\\", "/"):
    print(txt(call("import_media_file", {"paths": [os.path.abspath('assets/stock/music/pop-groove_mixkit-1147.mp3')]}))[:80])
    p = json.loads(txt(call("get_project", {})))
    new = next(m["id"] for m in p["media"] if m.get("path", "").endswith("pop-groove_mixkit-1147.mp3"))
    unused = [m["id"] for m in p["media"] if "scratchpad" in m.get("path", "").replace("\\", "/")]
    mc = json.loads(txt(call("get_clip", {"clip_ids": [music["id"]]})))["clips"][0]
    cmds = [{"command": "clip_delete", "input": {"ids": [music["id"]], "ripple": False}},
            {"command": "clip_add", "input": {"id": "music2", "trackId": mc["trackId"], "kind": "audio", "start": mc["start"], "duration": mc["duration"], "assetId": new,
                                              "inPoint": mc["inPoint"], "name": "Music", "patch": {"audio": mc["audio"]}, "mode": "free"}},
            {"command": "asset_remove", "input": {"ids": unused}}]
    r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Music from assets/stock"})))
    print("music", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])

print(txt(call("import_subtitles", {"path": os.path.abspath(W + 'IMG_0332_EN.srt'), "replace": True}))[:200])
p = json.loads(txt(call("get_project", {})))
cap = next(t for t in p["tracks"] if t.get("role") == "captions" or t["name"] == "Captions")
info = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in cap["clips"]]})))["clips"]
cmds = []
for c in info:
    t = dict(c["text"])
    t.update({"font": "archivo", "size": 62, "weight": 800, "color": "#ffffff", "background": "transparent", "shadow": 0.25, "outline": {"color": "#0b0b0b", "width": 0.13}})
    tr = dict(c["transform"]); tr["y"] = 235
    cmds.append({"command": "clip_update", "input": {"ids": [c["id"]], "patch": {"text": t, "transform": tr}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Caption style"})))
print("captions", r["applied"], r["failed"])
p = json.loads(txt(call("get_project", {})))
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
