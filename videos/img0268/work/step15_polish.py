import base64, json, sys
sys.path.insert(0, '../../../scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
ids = ["face_C1", "face_C3", "face_C4", "face_C5"]
S, UP = 0.62, 75
cl = json.loads(txt(call("get_clip", {"clip_ids": ids})))["clips"]
cmds = []
for c in cl:
    tr = dict(c["transform"], y=round(c["transform"]["y"] - UP * S))
    cmds.append({"command": "clip_update", "input": {"ids": [c["id"]], "patch": {"transform": tr}}})
    cmds.append({"command": "mask_update", "input": {"clipId": c["id"], "maskId": c["masks"][0]["id"], "patch": {"y": (800 + UP) / 1920}}})
# Trim the soft matte halo above the hair (values in clip space).
for cid, top in [("cut_foot_05", 672), ("cut_foot_14", 808)]:
    h = (1920 - top) / 1920
    cmds.append({"command": "mask_add", "input": {"clipId": cid, "mask": {"shape": "rectangle", "x": .5, "y": (top + 1920) / 2 / 1920, "width": 1, "height": h, "rotation": 0, "feather": .012, "roundness": 0, "invert": False, "opacity": 1}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Polish circles and cutouts"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])

p = 'videos/img0268/'
html = None
for c in [("k_ab", 10.0), ("k_ab2", 10.9), ("k_nr", 29.0), ("k_nr2", 29.9), ("k_c3", 16.9), ("k_c5", 35.5)]:
    for x in call("get_frame", {"time_seconds": c[1], "width": 400})["content"]:
        if x["type"] == "image":
            open(c[0] + ".png", "wb").write(base64.b64decode(x["data"]))
for name, a, b in [("full1", 0, 22), ("full2", 22, 44.8)]:
    for x in call("get_contact_sheet", {"count": 16, "from_seconds": a, "to_seconds": b})["content"]:
        if x["type"] == "image":
            open(name + ".png", "wb").write(base64.b64decode(x["data"]))
print(json.dumps({k: v for k, v in json.loads(txt(call("analyze_audio", {}))).items() if k in ("loudness_lufs", "peak_dbfs", "clipped_samples")}))
