"""Step 1+2 (IMG_0357, built as timeline "Felix Reel IMG_0357" inside the IMG_0359 project at the user's request):
import, tracks in house order, footage pieces + punch-ins (user grade), voice, B-roll, logo, outro, safe zone, music. Writes work/ids.json."""
import json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0357/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
GRADE = json.load(open('videos/img0332/work/user_grade.json'))
json.dump(GRADE, open(W + 'user_grade.json', 'w'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
ab = lambda p: os.path.abspath(p)
proj = lambda: json.loads(txt(call("get_project", {})))

NAME = "Felix Reel IMG_0357"
p = proj()
if p["name"] not in ("Untitled", NAME) or p["file"] not in (None, "") and NAME not in str(p["file"]):
    sys.exit("wrong project open: " + str(p["name"]))
if any(t["clips"] for t in p["tracks"]):
    sys.exit("timeline already has clips")
print(txt(call("project_update", {"name": NAME, "settings": {"width": 1080, "height": 1920, "fps": 30}}))[:120])
print(txt(call("sequence_rename", {"id": p["timeline"]["id"], "name": NAME}))[:120])

MUSIC = 'curiosity_mixkit-480.mp3'
SFX = ('whoosh_mixkit-1485.mp3', 'whoosh_mixkit-1489.mp3', 'whoosh_mixkit-1490.mp3', 'whoosh_mixkit-1491.mp3', 'whoosh_mixkit-1492.mp3',
       'click_mixkit-1133.mp3', 'tick_mixkit-2568.mp3', 'impact_mixkit-1143.mp3', 'cinematic-impact_mixkit-2896.mp3', 'monitor-beep_mixkit-918.mp3')
files = [W + 'IMG_0357_h264.mp4', W + 'voice_clean.wav', W + 'cut_CLARITY.webm', W + 'cut_COMMONSENSE.webm',
         'assets/brand/Felix REALESTATE GOLD BLACK.png', 'assets/brand/Felix End Card.mp4', 'assets/reels_safe_zone_1080x1920.png',
         'assets/stock/music/' + MUSIC] + sorted({b['file'] for b in plan['broll']}) + ['assets/stock/sfx/' + f for f in SFX]
r = json.loads(txt(call("import_media_file", {"paths": [ab(f) for f in files]})))
print(str(r)[:300])
# asset ids by file name (import result first, project media as fallback)
ids = {}
for it in (r.get("imported") or r.get("assets") or r.get("results") or []):
    if isinstance(it, dict) and (it.get("id") or it.get("asset_id")):
        ids[os.path.basename(it.get("path") or it.get("name") or "")] = it.get("id") or it.get("asset_id")
for m in proj()["media"]:
    ids.setdefault(os.path.basename(m.get("path") or m.get("name") or ""), m["id"])
missing = [os.path.basename(f) for f in files if os.path.basename(f) not in ids]
print(len(ids), "assets; missing:", missing)
if missing:
    json.dump({"import": r}, open(W + 'import_raw.json', 'w'), indent=1)
    sys.exit("missing assets")
dur = {m["id"]: m.get("duration_seconds") for m in proj()["media"]}
json.dump({"assets": ids, "dur": dur}, open(W + 'ids.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

# ---- tracks
p = proj()
byrole = {t.get("role") or t["name"]: t["id"] for t in p["tracks"]}
call("batch_edit", {"commands": [
    {"command": "track_update", "input": {"id": byrole["titles"], "patch": {"name": "Captions"}}},
    {"command": "track_update", "input": {"id": byrole["Overlay"], "patch": {"name": "Pop-ups"}}},
    {"command": "track_update", "input": {"id": byrole["main"], "patch": {"name": "Footage"}}}], "label": "Name tracks"})
for name, tid in [("Behind", "t57_behind"), ("Cutout", "t57_cutout"), ("B-roll", "t57_broll"), ("Face circle", "t57_face"), ("Circle ring", "t57_ring"),
                  ("Logo", "t57_logo"), ("Outro", "t57_outro"), ("Safe zone (hidden)", "t57_safe")]:
    call("track_add", {"id": tid, "kind": "video", "name": name})
for name, tid in [("SFX 2", "t57_sfx2"), ("SFX 3", "t57_sfx3")]:
    call("track_add", {"id": tid, "kind": "audio", "name": name})
ORDER = ["Safe zone (hidden)", "Outro", "Logo", "Captions", "Circle ring", "Face circle", "Pop-ups", "B-roll", "Cutout", "Behind", "Footage"]
for i, name in enumerate(ORDER):
    tid = next(t["id"] for t in proj()["tracks"] if t["name"] == name)
    call("track_move", {"id": tid, "index": i})
call("track_update", {"id": "t57_safe", "patch": {"hidden": True}})
p = proj(); T = {t["name"]: t["id"] for t in p["tracks"]}
print([t["name"] for t in p["tracks"]])

# ---- clips
FACE = (555, 975)


def tf(s):
    return {"x": round((540 - FACE[0]) * (s - 1)), "y": round((960 - FACE[1]) * (s - 1)), "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}


def audio(volume=0, fade_in=0, fade_out=1):
    return {"volume": volume, "fadeIn": fade_in, "fadeOut": fade_out, "enhance": False, "denoise": False}


cmds = []


def add(cid, track, kind, start, d, asset, in_point=0, name=None, patch=None):
    i = {"id": cid, "trackId": track, "kind": kind, "start": start, "duration": d, "assetId": asset, "inPoint": in_point, "mode": "free"}
    if name:
        i["name"] = name
    if patch:
        i["patch"] = patch
    cmds.append({"command": "clip_add", "input": i})


zooms = plan["zooms"]
scale_at = lambda f: [z["scale"] for z in zooms if z["frame"] <= f][-1]
marks = sorted({z["frame"] for z in zooms})
pos, n = 0, 0
for pc in plan["pieces"]:
    length = pc["src_out"] - pc["src_in"]
    edges = [0] + [m - pos for m in marks if pos < m < pos + length] + [length]
    for a, b in zip(edges, edges[1:]):
        n += 1
        s = scale_at(pos + a)
        add(f"f57_{n:02}", T["Footage"], "video", pos + a, b - a, ids["IMG_0357_h264.mp4"], pc["src_in"] + a, f"Foot {n:02}",
            {"transform": tf(s), "audio": audio(-60), "color": GRADE})
        add(f"v57_{n:02}", T["Voice"], "audio", pos + a, b - a, ids["voice_clean.wav"], pc["src_in"] + a, f"Voice {n:02}", {"audio": audio()})
    pos += length
for b in plan["broll"]:
    add("b57_" + b["id"], T["B-roll"], "video", b["start"], b["end"] - b["start"], ids[os.path.basename(b["file"])], b["in"], b["id"], {"color": GRADE, "audio": audio(-60)})
add("l57_logo", T["Logo"], "image", 0, plan["outro_at"], ids["Felix REALESTATE GOLD BLACK.png"], 0, "Felix logo", {"transform": tf(0.33) | {"x": 315, "y": -800, "scale": 0.33}})
OUT = 168
add("o57_outro", T["Outro"], "video", plan["outro_at"], OUT, ids["Felix End Card.mp4"], 2, "Felix outro")
total = plan["outro_at"] + OUT
add("s57_safe", T["Safe zone (hidden)"], "image", 0, total, ids["reels_safe_zone_1080x1920.png"], 0, "Safe zone guide")
add("m57_music", T["Music"], "audio", 0, total, ids[MUSIC], 0, "Music", {"audio": audio(-11, 0, 30)})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "IMG_0357 build (cut, B-roll, logo, outro, music)"})))
print({k: r[k] for k in r if k != "results"})
print([x for x in r.get("results", []) if not x.get("ok")][:4])
p = proj()
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
