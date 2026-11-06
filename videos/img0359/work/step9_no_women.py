"""Step 9 (user, 2026-11-04: no women in B-roll): drop SPRINT + TALK B-roll, cover cut 108 with a real zoom (foot_04 split at 152:
1.2 then 1.0) + blur transition, re-render P3 lower (it now sits over Abid, not B-roll)."""
import json, subprocess, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0359/work')
from lumen_call import call, rpc
from plan import face

W = 'videos/img0359/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
assert p["timeline"]["name"] == "Felix Reel IMG_0359" and str(p["file"]).endswith("IMG_0359.lumen")
GRADE = json.load(open(W + 'user_grade.json'))
br = [c for t in p["tracks"] if t["name"] == "B-roll" for c in t["clips"] if c["name"] in ("SPRINT", "TALK")]
brc = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in br]})))["clips"] if br else []
f4 = json.loads(txt(call("get_clip", {"clip_ids": ["foot_04"]})))["clips"][0]
assert f4["start"] == 108 and f4["duration"] == 181, (f4["start"], f4["duration"])
cmds = [{"command": "clip_delete", "input": {"ids": [c["id"] for c in br] + ["foot_04"], "ripple": False}}]
cmds += [{"command": "asset_remove", "input": {"ids": [c["assetId"]]}} for c in brc]


def tf(s, src):
    fx, fy = face(src)
    return {"x": round((540 - fx) * (s - 1)), "y": round((960 - fy) * (s - 1)), "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}


aud = {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}
for cid, start, dur, s, a, b in [("foot_04a", 108, 44, 1.2, 1.2, 1.248), ("foot_04b", 152, 137, 1.0, 1.04, 1.0)]:
    inp = f4["inPoint"] + start - 108
    cmds.append({"command": "clip_add", "input": {"id": cid, "trackId": f4["trackId"], "kind": "video", "start": start, "duration": dur, "assetId": f4["assetId"], "inPoint": inp,
                                                 "name": "Foot 04" + cid[-1], "mode": "free", "patch": {"transform": tf(s, (inp + dur / 2) / 30), "audio": aud, "color": GRADE}}})
    cmds.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "scale", "frame": 0, "value": a, "easing": "sine-in-out"}})
    cmds.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "scale", "frame": dur - 1, "value": b, "easing": "sine-in-out"}})
cmds.append({"command": "clip_setTransition", "input": {"id": "foot_04a", "transition": {"kind": "blur", "duration": 5, "align": "center"}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "No women in B-roll: drop SPRINT + TALK, zoom covers cut 108"})))
print("edit", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
subprocess.run([sys.executable, "-X", "utf8", W + "step3_popups.py", "P3_Talk"], check=True)
subprocess.run([sys.executable, "-X", "utf8", W + "step4_place.py", "P3_Talk"], check=True)
for f in (107, 108):
    c = json.loads(txt(call("get_clips_at", {"frame": f})))["clips"]
    print(f, [(x["name"], x.get("transform", {}).get("scale")) for x in c if x.get("track") in ("B-roll", "Footage")])
subprocess.run([sys.executable, "-X", "utf8", W + "look.py", "nowomen", "2.9", "3.5", "3.7", "4.4", "5.3", "5.9", "6.2"], check=True)
