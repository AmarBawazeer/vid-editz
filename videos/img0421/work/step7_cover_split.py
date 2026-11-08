"""Step 7 (user: use the split-screen shot for the thumbnail): rebuild "Cover IMG_0421" from the split at reel frame 1065
(host top, Abdullah bottom, gold seam), 80 % title on the seam, logo top-right inside the 3:4 grid crop. Exports both PNGs."""
import json, subprocess, sys
import numpy as np
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0421/work/'
A = json.load(open(W + 'ids.json'))['assets']
SRC = {c["id"][:4]: c for c in json.load(open(W + 'cover_split_src.json'))}
F = 1104
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
call("sequence_open", {"id": "seq_cover0421"})
p = proj(); assert p["timeline"]["name"] == "Cover IMG_0421"
if "Divider" not in [t["name"] for t in p["tracks"]]:
    call("track_add", {"id": "cv_div", "kind": "video", "name": "Divider"})
    names = [t["name"] for t in proj()["tracks"]]
    call("track_move", {"id": "cv_div", "index": names.index("Overlay")})
names = [t["name"] for t in proj()["tracks"]]
if names.index("Divider") > names.index("Overlay"):                     # the gold seam sits above both panels
    call("track_move", {"id": {t["name"]: t["id"] for t in proj()["tracks"]}["Divider"], "index": names.index("Overlay")})
p = proj(); T = {t["name"]: t["id"] for t in p["tracks"]}
call("batch_edit", {"commands": [{"command": "clip_delete", "input": {"ids": [c["id"] for t in p["tracks"] for c in t["clips"]], "ripple": False}}], "label": "clear cover"})


def at(c, prop):
    k = c["keyframes"].get(prop)
    if not k:
        return c["transform"][prop]
    off = F - c["start"]
    return float(np.interp(off, [q["frame"] for q in k], [q["value"] for q in k]))


tr = lambda y, x=0, s=1: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
OL = {"color": "#000000", "width": 0.11}
serif = lambda c, size, color="#FFFFFF", italic=False, w=700: {"content": c, "font": "fraunces", "size": size, "weight": w, "color": color, "italic": italic, "align": "center",
                                                               "letterSpacing": -0.015, "lineHeight": 1, "uppercase": False, "shadow": 1, "outline": OL, "background": "transparent",
                                                               "glow": None, "extrude": 0, "bevel": False, "material": "matte"}
label = lambda c, size: dict(serif(c, size), font="sans", weight=800, uppercase=True, letterSpacing=0.14, outline={"color": "#000000", "width": 0.16})
D, aud = 30, {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}
GR = {"contrast": 8, "saturation": 10, "temperature": 3}
cmds = []
for key, track in (("splA", "Overlay"), ("splB", "Main")):
    c = SRC[key]
    patch = {"transform": tr(round(at(c, "y")), round(at(c, "x")), c["transform"]["scale"]), "color": GR, "audio": aud}
    if c.get("crop"):
        patch["crop"] = c["crop"]
    cmds.append({"command": "clip_add", "input": {"id": "cv_" + key, "trackId": T[track], "kind": "video", "start": 0, "duration": D, "assetId": A["IMG_0421_clean.mp4"],
                                                  "inPoint": c["inPoint"] + F - c["start"], "name": "Cover " + ("host" if key == "splA" else "Abdullah"), "mode": "free", "patch": patch}})
cmds += [
    {"command": "clip_add", "input": {"id": "cv_divider", "trackId": T["Divider"], "kind": "image", "start": 0, "duration": D, "assetId": A["split_divider.png"], "inPoint": 0,
                                      "name": "Split divider", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_label", "trackId": T["Titles"], "kind": "text", "start": 0, "duration": D, "name": "Cover label", "mode": "free",
                                      "patch": {"text": label("Government subsidy", 44), "transform": tr(-178)}}},
    {"command": "clip_add", "input": {"id": "cv_80", "trackId": T["Title 2"], "kind": "text", "start": 0, "duration": D, "name": "Cover 80%", "mode": "free",
                                      "patch": {"text": serif("80%", 300, "#FFC845", w=800), "transform": tr(-10)}}},
    {"command": "clip_add", "input": {"id": "cv_sub", "trackId": T["Title 3"], "kind": "text", "start": 0, "duration": D, "name": "Cover line", "mode": "free",
                                      "patch": {"text": serif("on drip irrigation", 96, italic=True), "transform": tr(172)}}},
    # logo top-right, pushed down into the 3:4 crop (wordmark centre (852, 136) in the PNG -> (852, 330))
    {"command": "clip_add", "input": {"id": "cv_logo", "trackId": T["Logo"], "kind": "image", "start": 0, "duration": D, "assetId": A["logo_shadow.png"], "inPoint": 0,
                                      "name": "Felix logo", "mode": "free", "patch": {"transform": tr(330 - 136)}}},
]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover IMG_0421 (split)"})))
print({k: r[k] for k in r if k != "results"}, [x for x in r.get("results", []) if not x.get("ok")][:3])
print([(t["name"], [c["id"] for c in t["clips"]]) for t in proj()["tracks"]])

open(W + 'f.json', 'w').write('{"time_seconds": 0.5, "width": 1080}')
print(subprocess.run([sys.executable, '-X', 'utf8', 'scripts/lumen_call.py', 'get_frame', '@' + W + 'f.json', '--out', 'videos/img0421/IMG_0421_cover.png'],
                     capture_output=True, text=True).stdout[-60:])
call("sequence_open", {"id": "seq_img0421"})
print(proj()["timeline"]["name"], txt(call("save_project", {}))[:80])
