"""Step 1: name the project, 1080x1920, import assets (B-roll comes in step 2), shape the tracks, pick the music by beat. Writes work/ids.json."""
import json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0359/work/'
NAME = "Felix Reel IMG_0359"
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
ab = lambda p: os.path.abspath(p)

p = json.loads(txt(call("get_project", {})))
if p["media"] or p["duration_frames"] or p["file"]:
    sys.exit("project not empty: " + str(p["name"]))
print(txt(call("project_update", {"name": NAME, "settings": {"width": 1080, "height": 1920, "fps": 30}}))[:200])
print(txt(call("sequence_rename", {"id": p["timeline"]["id"], "name": NAME}))[:100])

MUSIC = ['basketball-training_mixkit-349.mp3', 'need-for-speed_mixkit-369.mp3', 'try-me_mixkit-235.mp3', 'pop-groove_mixkit-1147.mp3']
SFX = ['whoosh_mixkit-1485.mp3', 'whoosh_mixkit-1489.mp3', 'whoosh_mixkit-1490.mp3', 'whoosh_mixkit-1491.mp3', 'click_mixkit-1133.mp3',
       'tick_mixkit-2568.mp3', 'impact_mixkit-1143.mp3', 'cinematic-impact_mixkit-2896.mp3', 'riser_mixkit-2283.mp3',
       'paper-slide_mixkit-1530.mp3', 'paper-quick-movement_mixkit-2380.mp3', 'paper-quick-slice_mixkit-2384.mp3',
       'writing-scribble_mixkit-2369.mp3', 'duct-tape_mixkit-3102.mp3']
files = [W + 'IMG_0359_h264.mp4', W + 'voice_clean.wav', 'assets/brand/Felix REALESTATE GOLD BLACK.png', 'assets/brand/Felix End Card.mp4',
         'assets/reels_safe_zone_1080x1920.png']
files += ['assets/stock/sfx/' + f for f in SFX] + ['assets/stock/music/' + m for m in MUSIC]
print(txt(call("import_media_file", {"paths": [ab(f) for f in files]}))[:300])

ovl = next(t for t in p["tracks"] if t["name"] == "Overlay")
main = next(t for t in p["tracks"] if t.get("role") == "main")
cmds = [{"command": "track_update", "input": {"id": ovl["id"], "patch": {"name": "Pop-ups"}}},
        {"command": "track_update", "input": {"id": main["id"], "patch": {"name": "Footage"}}}]
print(txt(call("batch_edit", {"commands": cmds, "label": "Name tracks"}))[:200])
for name, tid in [("B-roll", "trk_broll"), ("Logo", "trk_logo"), ("Outro", "trk_outro"), ("Safe zone (hidden)", "trk_safe")]:
    call("track_add", {"id": tid, "kind": "video", "name": name})
for name, tid in [("SFX 2", "trk_sfx2"), ("SFX 3", "trk_sfx3")]:
    call("track_add", {"id": tid, "kind": "audio", "name": name})
p = json.loads(txt(call("get_project", {})))
print(p["settings"], [(t["name"], t["kind"]) for t in p["tracks"]])
ids = {os.path.basename(m["path"]): m["id"] for m in p["media"] if m.get("path")}
dur = {m["id"]: m.get("duration_seconds") for m in p["media"]}
json.dump({"assets": ids, "dur": dur}, open(W + 'ids.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(ids), "assets")
for m in MUSIC:
    t = txt(call("detect_beats", {"asset_id": ids[m]}))
    try:
        b = json.loads(t)
        print(m, {k: b.get(k) for k in ("bpm", "confidence")}, "dur", dur.get(ids[m]), "first beats", [round(x, 2) for x in (b.get("beats") or b.get("beat_seconds") or [])[:4]])
    except ValueError:
        print(m, t[:200])
