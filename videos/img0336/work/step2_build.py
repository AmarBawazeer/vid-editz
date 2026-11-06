"""Step 2: the layered timeline (footage pieces + punch-ins, voice, B-roll, logo, outro, safe zone, music). User grade on footage + B-roll."""
import json, os, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0336/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
meta = json.load(open(W + 'ids.json', encoding='utf-8'))
GRADE = json.load(open(W + 'user_grade.json'))
A = meta['assets']
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0336":
    sys.exit("wrong timeline open")
if any(t["clips"] for t in p["tracks"]):
    sys.exit("timeline already has clips")
T = {t["name"]: t["id"] for t in p["tracks"]}


def face(f):
    """Face centre (px in the 1080x1920 frame) at timeline frame f."""
    return (505, 790) if f >= 419 else (575, 795)


def tf(s, f):
    fx, fy = face(f)
    return {"x": round((540 - fx) * (s - 1)), "y": round((960 - fy) * (s - 1)), "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}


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
        add(f"foot_{n:02}", T["Footage"], "video", pos + a, b - a, A["IMG_0336_h264.mp4"], pc["src_in"] + a, f"Foot {n:02}",
            {"transform": tf(s, pos + a), "audio": audio(-60), "color": GRADE})
        add(f"voice_{n:02}", T["Voice"], "audio", pos + a, b - a, A["voice_clean.wav"], pc["src_in"] + a, f"Voice {n:02}", {"audio": audio()})
    pos += length

for b in plan["broll"]:
    add("br_" + b["id"], T["B-roll"], "video", b["start"], b["end"] - b["start"], A[os.path.basename(b["file"])], b["in"], b["id"],
        {"color": GRADE})

add("logo", T["Logo"], "image", 0, plan["outro_at"], A["Felix REALESTATE GOLD BLACK.png"], 0, "Felix logo", {"transform": tf(0.33, 0) | {"x": 315, "y": -800}})
OUT = 168
add("outro", T["Outro"], "video", plan["outro_at"], OUT, A["Felix End Card.mp4"], 2, "Felix outro")
total = plan["outro_at"] + OUT
add("safe", T["Safe zone (hidden)"], "image", 0, total, A["reels_safe_zone_1080x1920.png"], 0, "Safe zone guide")
add("music", T["Music"], "audio", 0, total, A["close-up_mixkit-1167.mp3"], 0, "Music", {"audio": audio(-11, 0, 30)})

r = call("batch_edit", {"commands": cmds, "label": "Felix reel build (cut, B-roll, logo, outro, music)"})
res = json.loads(txt(r))
print({k: res[k] for k in res if k != "results"})
print([x for x in res.get("results", []) if not x.get("ok")][:4])
p = json.loads(txt(call("get_project", {})))
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
print("footage pieces:", [(c["name"], c["start"], c["duration"]) for t in p["tracks"] if t["name"] == "Footage" for c in t["clips"]])
