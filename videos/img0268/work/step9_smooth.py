"""Step 9: cover every cut. B-roll spans the cut, transitions and a new zoom on the rest, slow push/pull on all footage."""
import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
foot = next(t for t in p["tracks"] if t["name"] == "Footage")["clips"]
info = {c["id"]: c for c in json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in foot]})))["clips"]}
cmds = []
FX, FY = 470, 800
NEW = {"foot_03": 1.0, "foot_14": 1.0, "foot_18": 1.0}
for i, (cid, c) in enumerate(sorted(info.items())):
    s = NEW.get(cid, c["transform"]["scale"])
    tr = dict(c["transform"], scale=s, x=round((540 - FX) * (s - 1)), y=round((960 - FY) * (s - 1)))
    cmds.append({"command": "clip_update", "input": {"ids": [cid], "patch": {"transform": tr}}})
    a, b = (s, round(s * 1.04, 3)) if i % 2 == 0 else (round(s * 1.04, 3), s)
    cmds.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "scale", "frame": 0, "value": a, "easing": "sine-in-out"}})
    cmds.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "scale", "frame": c["duration"] - 1, "value": b, "easing": "sine-in-out"}})
for cid, edge, frame in [("br_West", "end", 291), ("br_Laptop", "start", 335), ("br_Laptop", "end", 392), ("br_Towers", "start", 466), ("br_Towers", "end", 542),
                         ("br_Plane2", "end", 943), ("br_Metro", "start", 1025)]:
    cmds.append({"command": "clip_trim", "input": {"id": cid, "edge": edge, "frame": frame, "ripple": False}})
for cid, kind, d in [("foot_02", "zoom", 6), ("foot_03", "blur", 6), ("foot_04", "dissolve", 5), ("foot_11", "zoom", 5), ("foot_12", "blur", 8), ("foot_13", "zoom", 5),
                     ("foot_14", "dissolve", 6), ("foot_18", "zoom", 6), ("br_West", "blur", 5), ("br_Clock", "dissolve", 4), ("br_Flags", "dissolve", 5)]:
    cmds.append({"command": "clip_setTransition", "input": {"id": cid, "transition": {"kind": kind, "duration": d, "align": "center"}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover every cut"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:4])
if r["failed"]:
    sys.exit(1)
print("cut | top picture just before / at the cut")
for f in (97, 112, 178, 285, 341, 391, 473, 535, 723, 850, 1031, 1122):
    tops = []
    for fr in (f - 1, f):
        c = json.loads(txt(call("get_clips_at", {"frame": fr})))["clips"]
        v = [x for x in c if x.get("kind") == "video" and x["track"] in ("B-roll", "Footage")]
        tops.append(v[0]["name"] if v else "?")
    print(f, tops)
for name, a, b, n in [("s_a", 3.0, 6.4, 6), ("s_b", 8.0, 19.0, 8), ("s_c", 23.6, 29.0, 6), ("s_d", 33.8, 39.0, 6)]:
    for c in call("get_contact_sheet", {"count": n, "from_seconds": a, "to_seconds": b})["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
print(txt(call("save_project", {})))
