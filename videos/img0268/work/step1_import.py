"""Step 1: import assets, shape the tracks, clear the old cut on the copy. Writes work/ids.json."""
import json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
ab = lambda p: os.path.abspath(p)

files = [W + 'voice_clean.wav', 'assets/brand/Felix REALESTATE GOLD BLACK.png', 'assets/brand/Felix End Card.mp4',
         'assets/reels_safe_zone_1080x1920.png', 'assets/stock/music/night-sky-hip-hop_mixkit-970.mp3']
files += sorted({b['file'] for b in plan['broll']}) + sorted({s['file'] for s in plan['sfx']}) + ['assets/stock/sfx/whoosh_mixkit-1489.mp3']
r = call("import_media_file", {"paths": [ab(f) for f in files]})
print(txt(r)[:500])

p = json.loads(txt(call("get_project", {})))
print(p["timeline"], len(p["media"]))
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
main = next(t for t in p["tracks"] if t.get("role") == "main")
cmds = []
if main["clips"]:
    cmds.append({"command": "clip_delete", "input": {"ids": [c["id"] for c in main["clips"]], "ripple": False}})
ovl = next(t for t in p["tracks"] if t["name"] == "Overlay")
cmds.append({"command": "track_update", "input": {"id": ovl["id"], "patch": {"name": "Pop-ups"}}})
cmds.append({"command": "track_update", "input": {"id": main["id"], "patch": {"name": "Footage"}}})
print(txt(call("batch_edit", {"commands": cmds, "label": "Clear old cut, name tracks"})))
for name, tid in [("B-roll", "trk_broll"), ("Logo", "trk_logo"), ("Outro", "trk_outro"), ("Safe zone (hidden)", "trk_safe")]:
    print(txt(call("track_add", {"id": tid, "kind": "video", "name": name})))
for name, tid in [("SFX 2", "trk_sfx2"), ("SFX 3", "trk_sfx3")]:
    print(txt(call("track_add", {"id": tid, "kind": "audio", "name": name})))
print(txt(call("track_move", {"id": "trk_broll", "index": 0})))
p = json.loads(txt(call("get_project", {})))
print([(t["id"], t["name"], t["kind"]) for t in p["tracks"]])
ids = {os.path.basename(m["path"]): m["id"] for m in p["media"] if m.get("path")}
dur = {m["id"]: m.get("duration_seconds") for m in p["media"]}
json.dump({"assets": ids, "dur": dur}, open(W + 'ids.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(ids), list(ids)[:30])
