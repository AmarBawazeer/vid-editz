"""Step 6: editable cover as its own timeline "Cover IMG_0421" in the same Lumen project, exported with get_frame (1080 wide)
to videos/img0421/IMG_0421_cover.png plus the 3:4 grid crop (y 240-1680). Switches back to the reel timeline at the end."""
import json, subprocess, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0421/work/'
A = json.load(open(W + 'ids.json'))['assets']
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
assert p["name"] == "Felix Reel IMG_0421", p["name"]
if "Cover IMG_0421" not in txt(call("list_timelines", {})):
    call("sequence_create", {"id": "seq_cover0421", "name": "Cover IMG_0421", "settings": {"width": 1080, "height": 1920, "fps": 30}, "open": True})
else:
    call("sequence_open", {"id": "seq_cover0421"})
p = proj(); assert p["timeline"]["name"] == "Cover IMG_0421"
T = {t["name"]: t["id"] for t in p["tracks"]}
if any(t["clips"] for t in p["tracks"]):
    call("batch_edit", {"commands": [{"command": "clip_delete", "input": {"ids": [c["id"] for t in p["tracks"] for c in t["clips"]], "ripple": False}}], "label": "clear cover"})
for nm, tid in [("Title 2", "cv_t2"), ("Title 3", "cv_t3"), ("Logo", "cv_logo")]:
    if nm not in T:
        call("track_add", {"id": tid, "kind": "video", "name": nm})
p = proj(); T = {t["name"]: t["id"] for t in p["tracks"]}

tr = lambda y, x=0, s=1: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
OL = {"color": "#000000", "width": 0.11}
serif = lambda c, size, color="#FFFFFF", italic=False, w=700: {"content": c, "font": "fraunces", "size": size, "weight": w, "color": color, "italic": italic, "align": "center",
                                                               "letterSpacing": -0.015, "lineHeight": 1, "uppercase": False, "shadow": 1, "outline": OL, "background": "transparent",
                                                               "glow": None, "extrude": 0, "bevel": False, "material": "matte"}
label = lambda c, size: dict(serif(c, size), font="sans", weight=800, uppercase=True, letterSpacing=0.14, outline={"color": "#000000", "width": 0.16})
D = 30
cmds = [
    {"command": "clip_add", "input": {"id": "cv_foot", "trackId": T["Main"], "kind": "video", "start": 0, "duration": D, "assetId": A["IMG_0421_clean.mp4"], "inPoint": 135,
                                      "name": "Cover frame", "mode": "free", "patch": {"transform": tr(-40, 0, 1.06), "color": {"contrast": 8, "saturation": 10, "temperature": 3},
                                                                                        "audio": {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}}}},
    {"command": "clip_add", "input": {"id": "cv_label", "trackId": T["Titles"], "kind": "text", "start": 0, "duration": D, "name": "Cover label", "mode": "free",
                                      "patch": {"text": label("Government subsidy", 46), "transform": tr(330 - 960)}}},
    {"command": "clip_add", "input": {"id": "cv_80", "trackId": T["Title 2"], "kind": "text", "start": 0, "duration": D, "name": "Cover 80%", "mode": "free",
                                      "patch": {"text": serif("80%", 300, "#FFC845", w=800), "transform": tr(520 - 960)}}},
    {"command": "clip_add", "input": {"id": "cv_sub", "trackId": T["Title 3"], "kind": "text", "start": 0, "duration": D, "name": "Cover line", "mode": "free",
                                      "patch": {"text": serif("on drip irrigation", 96, italic=True), "transform": tr(705 - 960)}}},
    # logo bottom centre, inside the 3:4 grid crop: wordmark centre (852, 136) in the PNG -> (540, 1580)
    {"command": "clip_add", "input": {"id": "cv_logo", "trackId": T["Logo"], "kind": "image", "start": 0, "duration": D, "assetId": A["logo_shadow.png"], "inPoint": 0,
                                      "name": "Felix logo", "mode": "free", "patch": {"transform": tr(1580 - 136, 540 - 852, 1.25)}}},
]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover IMG_0421"})))
print({k: r[k] for k in r if k != "results"}, [x for x in r.get("results", []) if not x.get("ok")][:3])
