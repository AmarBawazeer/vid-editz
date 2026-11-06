"""Step 2: the layered timeline (footage pieces + punch-ins, voice, B-roll, logo, outro, safe zone, music, SFX)."""
import json, math, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
meta = json.load(open(W + 'ids.json', encoding='utf-8'))
A, DUR = meta['assets'], meta['dur']
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
T = {t["name"]: t["id"] for t in p["tracks"]}
FX, FY = 470, 800


def tf(s, x=0, y=0):
    return {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}


def audio(volume=0, fade_in=0, fade_out=1):
    return {"volume": volume, "fadeIn": fade_in, "fadeOut": fade_out, "enhance": False, "denoise": False}


cmds = []


def add(cid, track, kind, start, dur, asset, in_point=0, name=None, patch=None):
    i = {"id": cid, "trackId": track, "kind": kind, "start": start, "duration": dur, "assetId": asset, "inPoint": in_point, "mode": "free"}
    if name:
        i["name"] = name
    if patch:
        i["patch"] = patch
    cmds.append({"command": "clip_add", "input": i})


cmds.append({"command": "track_move", "input": {"id": "trk_broll", "index": 5}})
cmds.append({"command": "track_update", "input": {"id": "trk_safe", "patch": {"hidden": True}}})

# Footage (picture, own sound silenced) and clean voice: same cuts. Pieces split again at each punch-in.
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
        add(f"foot_{n:02}", T["Footage"], "video", pos + a, b - a, A["IMG_0268.MOV"], pc["src_in"] + a, f"Foot {n:02}",
            {"transform": tf(s, round((540 - FX) * (s - 1)), round((960 - FY) * (s - 1))), "audio": audio(-60)})
        add(f"voice_{n:02}", T["Voice"], "audio", pos + a, b - a, A["voice_clean.wav"], pc["src_in"] + a, f"Voice {n:02}", {"audio": audio()})
    pos += length

for b in plan["broll"]:
    add("br_" + b["id"], T["B-roll"], "video", b["start"], b["end"] - b["start"], A[os.path.basename(b["file"])], b["in"], b["id"])

add("logo", T["Logo"], "image", 0, plan["outro_at"], A["Felix REALESTATE GOLD BLACK.png"], 0, "Felix logo", {"transform": tf(0.33, 315, -800)})
OUT = 168
add("outro", T["Outro"], "video", plan["outro_at"], OUT, A["Felix End Card.mp4"], 2, "Felix outro")
total = plan["outro_at"] + OUT
add("safe", T["Safe zone (hidden)"], "image", 0, total, A["reels_safe_zone_1080x1920.png"], 0, "Safe zone guide")
add("music", T["Music"], "audio", 0, total, A["night-sky-hip-hop_mixkit-970.mp3"], 0, "Music", {"audio": audio(-17, 0, 30)})

# SFX: each sound goes on the first of the three tracks free at that moment.
tracks = [T["Sound effects"], T["SFX 2"], T["SFX 3"]]
free = [0, 0, 0]
sfx = plan["sfx"] + [{"file": "assets/stock/sfx/whoosh_mixkit-1489.mp3", "at": plan["outro_at"], "db": -20}]
for i, s in enumerate(sorted(sfx, key=lambda x: x["at"])):
    aid = A[os.path.basename(s["file"])]
    d = math.ceil(DUR[aid] * 30)
    k = next((j for j in range(3) if free[j] <= s["at"]), 2)
    add(f"sfx_{i:02}", tracks[k], "audio", s["at"], d, aid, 0, os.path.basename(s["file"]).split("_")[0], {"audio": audio(s["db"])})
    free[k] = s["at"] + d

r = call("batch_edit", {"commands": cmds, "label": "Felix reel build (cut, B-roll, logo, outro, sound)"})
res = json.loads(txt(r))
print({k: res[k] for k in res if k != "results"})
print([x for x in res.get("results", []) if not x.get("ok")][:4])
print(json.dumps(call("list_timelines", {})["content"][0]["text"])[:300])
r = call("get_clips_at", {"time_seconds": 8.0})
print(txt(r)[:900])
