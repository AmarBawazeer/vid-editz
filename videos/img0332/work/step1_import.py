"""Step 1: name the project, import assets, shape the tracks, pick the music by beat. Writes work/ids.json."""
import json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
M = 'C:/Users/felix/AppData/Local/Temp/claude/8d22f68be27d600d/9442bd1a-cce8-44a5-9775-9606aea177c4/scratchpad/music/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
ab = lambda p: os.path.abspath(p)

p = json.loads(txt(call("get_project", {})))
if p["media"] or p["duration_frames"] or p["file"]:
    sys.exit("project not empty: " + str(p["name"]))
print(txt(call("project_update", {"name": "Felix Reel IMG_0332"})))
print(txt(call("sequence_rename", {"id": p["timeline"]["id"], "name": "Felix Reel IMG_0332"})))

files = [W + 'IMG_0332_h264.mp4', W + 'voice_clean.wav', 'assets/brand/Felix REALESTATE GOLD BLACK.png', 'assets/brand/Felix End Card.mp4',
         'assets/reels_safe_zone_1080x1920.png']
files += sorted({b['file'] for b in plan['broll']})
files += ['assets/stock/sfx/' + f for f in ('whoosh_mixkit-1485.mp3', 'whoosh_mixkit-1489.mp3', 'whoosh_mixkit-1490.mp3', 'whoosh_mixkit-1714.mp3',
                                           'click_mixkit-1133.mp3', 'tick_mixkit-2568.mp3', 'impact_mixkit-1143.mp3', 'riser_mixkit-2283.mp3',
                                           'cinematic-impact_mixkit-2896.mp3')]
files += [M + f'{i}.mp3' for i in (288, 5, 801, 250, 200, 1147)]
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
print([(t["name"], t["kind"]) for t in p["tracks"]])
ids = {os.path.basename(m["path"]): m["id"] for m in p["media"] if m.get("path")}
dur = {m["id"]: m.get("duration_seconds") for m in p["media"]}
json.dump({"assets": ids, "dur": dur}, open(W + 'ids.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(ids))
for i in (288, 5, 801, 250, 200, 1147):
    r = call("detect_beats", {"asset_id": ids[f"{i}.mp3"]})
    t = txt(r)
    try:
        b = json.loads(t)
        print(i, {k: b.get(k) for k in ("bpm", "confidence")}, "first beats", [round(x, 2) for x in (b.get("beats") or [])[:4]])
    except ValueError:
        print(i, t[:200])
