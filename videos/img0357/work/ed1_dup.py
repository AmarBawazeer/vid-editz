"""Editorial redesign of IMG_0357, step 1: duplicate the user's timeline as "Felix Reel IMG_0357 editorial", strip the old
Gen-Z graphics (pop-ups, circle rings, SFX) from the copy only, and grab background frames at every graphic's time for layout.
The original timeline is not touched. Usage: ed1_dup.py"""
import base64, json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0357/work/'; ED = W + 'ed/'
os.makedirs(ED, exist_ok=True)
NAME = "Felix Reel IMG_0357 editorial"
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "ed", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
if p["name"] != "Felix Reel IMG_0357":
    sys.exit("IMG_0357 is not the open project: " + str(p["name"]))
print("history:", [(x["label"], x["by"], x["seconds_ago"]) for x in json.loads(txt(call("get_history", {})))["undo"][:5]])
tls = json.loads(txt(call("list_timelines", {})))["timelines"]
ed = next((t for t in tls if t["name"] == NAME), None)
if ed:
    call("sequence_open", {"id": ed["id"]}); print("opened existing", ed["id"])
else:
    src = next(t["id"] for t in tls if t["name"] == "Felix Reel IMG_0357")
    r = txt(call("sequence_duplicate", {"id": src, "name": NAME, "open": True})); print("duplicated:", r[:200])
p = proj()
assert p["timeline"]["name"] == NAME, p["timeline"]
T = {t["name"]: t for t in p["tracks"]}
ids = [c["id"] for n in ("Pop-ups", "Circle ring", "Sound effects", "SFX 2", "SFX 3") for c in T[n]["clips"]]
if ids:
    r = json.loads(txt(call("batch_edit", {"commands": [{"command": "clip_delete", "input": {"ids": ids, "ripple": False}}], "label": "Strip old graphics (editorial copy)"})))
    print("stripped", len(ids), "clips:", r.get("applied"), r.get("failed"))
json.dump({"timeline": p["timeline"], "tracks": {n: t["id"] for n, t in T.items()}}, open(ED + 'ids.json', 'w'), indent=1)
# background frames for layout (timeline seconds)
SHOTS = {"P1a": 3.2, "P1b": 5.5, "P2a": 8.0, "P2b": 10.0, "P3a": 12.0, "P3b": 13.5, "P4a": 14.5, "P4b": 16.0, "P5a": 18.9, "P5b": 20.0,
         "P6a": 21.5, "P6b": 23.0, "P7a": 26.0, "P7b": 27.5, "P8a": 29.8, "P8b": 30.6, "P9a": 32.0, "P9b": 34.5, "B1": 1.0, "B2": 17.2}
for k, s in SHOTS.items():
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{ED}bg_{k}.png", "wb").write(base64.b64decode(x["data"]))
print("frames saved", len(SHOTS))
