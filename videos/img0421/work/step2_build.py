"""Step 2: tracks + base layers on "Felix Reel IMG_0421": footage pieces (silences cut) with alternating framing and a slow 4 % push,
voice (clean, inside the same file) as separate audio pieces, logo, outro (fades in over the last word, whoosh), hidden safe-zone guide."""
import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0421/work/'
plan = json.load(open(W + 'plan.json'))
A = json.load(open(W + 'ids.json'))['assets']
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
if p["timeline"]["name"] != "Felix Reel IMG_0421":
    sys.exit("wrong timeline open: " + p["timeline"]["name"])
if any(t["clips"] for t in p["tracks"]):
    sys.exit("timeline already has clips")

# ---- tracks, top down: Safe · Outro · Logo · Pop-ups · Divider · Split A · Split B · Footage | Voice · SFX
T = {t["name"]: t["id"] for t in p["tracks"]}
if "Main" in T:
  call("track_update", {"id": T["Main"], "patch": {"name": "Footage"}})
  call("track_update", {"id": T["Overlay"], "patch": {"name": "Split B"}})
  call("track_update", {"id": T["Titles"], "patch": {"name": "Pop-ups"}})
  call("track_update", {"id": T["Sound effects"], "patch": {"name": "SFX"}})
  call("track_remove", {"id": T["Music"]})
  for name, tid in [("Split A", "trk_splitA"), ("Divider", "trk_div"), ("Logo", "trk_logo"), ("Outro", "trk_outro"), ("Safe zone (hidden)", "trk_safe")]:
      call("track_add", {"id": tid, "kind": "video", "name": name})
names = lambda: [t["name"] for t in proj()["tracks"]]
order = ["Safe zone (hidden)", "Outro", "Logo", "Pop-ups", "Divider", "Split A", "Split B", "Footage"]
for i, name in enumerate(order):
    if names().index(name) != i:
        call("track_move", {"id": {t["name"]: t["id"] for t in proj()["tracks"]}[name], "index": i})
p = proj(); T = {t["name"]: t["id"] for t in p["tracks"]}
print(names())


def tf(s, x=0, y=0):
    return {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}


def audio(volume=0, fade_in=0, fade_out=0):
    return {"volume": volume, "fadeIn": fade_in, "fadeOut": fade_out, "enhance": False, "denoise": False}


cmds = []


def add(cid, track, kind, start, dur, asset, in_point=0, name=None, patch=None):
    i = {"id": cid, "trackId": track, "kind": kind, "start": start, "duration": dur, "assetId": asset, "inPoint": in_point, "mode": "free"}
    if name:
        i["name"] = name
    if patch:
        i["patch"] = patch
    cmds.append({"command": "clip_add", "input": i})


V = A["IMG_0421_clean.mp4"]
GRADE = {"contrast": 6, "saturation": 8, "temperature": 3}         # light: sunny farm footage, a touch richer
pos = 0
for n, pc in enumerate(plan["pieces"], 1):
    L = pc["src_out"] - pc["src_in"]
    s = 1.0 if n % 2 else 1.12                                       # every cut changes the framing
    pc.update({"start": pos, "dur": L, "scale": s, "id": f"foot_{n:02}"})
    add(pc["id"], T["Footage"], "video", pos, L, V, pc["src_in"], f"Foot {n:02}", {"transform": tf(s, 0, -10 if s > 1 else 0), "audio": audio(-60), "color": GRADE})
    add(f"voice_{n:02}", T["Voice"], "audio", pos, L, V, pc["src_in"], f"Voice {n:02}", {"audio": audio(0)})
    pos += L
end = pos
last_word_src = 153.92
outro_at = end - round((plan["pieces"][-1]["src_out"] / 30 - last_word_src) * 30) - 8
OUT = 168
add("logo", T["Logo"], "image", 0, outro_at + 8, A["logo_shadow.png"], 0, "Felix logo")
add("outro", T["Outro"], "video", outro_at, OUT, A["Felix End Card.mp4"], 2, "Felix outro",
    {"animation": {"in": {"preset": "fade", "duration": 10}}})
total = max(end, outro_at + OUT)
add("safe", T["Safe zone (hidden)"], "image", 0, total, A["reels_safe_zone_1080x1920.png"], 0, "Safe zone guide")
add("sfx_outro", T["SFX"], "audio", outro_at - 4, 45, A["whoosh_mixkit-1491.mp3"], 0, "Whoosh outro", {"audio": audio(-20, 0, 6)})
cmds.append({"command": "track_update", "input": {"id": T["Safe zone (hidden)"], "patch": {"hidden": True}}})

r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "IMG_0421 base: cut, voice, logo, outro"})))
print({k: r[k] for k in r if k != "results"}, [x for x in r.get("results", []) if not x.get("ok")][:4])

# slow push / pull on every footage piece (alternating direction)
kc = []
for i, pc in enumerate(plan["pieces"]):
    s = pc["scale"]
    a, b = (s, round(s * 1.04, 3)) if i % 2 == 0 else (round(s * 1.04, 3), s)
    kc.append({"command": "keyframe_set", "input": {"clipId": pc["id"], "prop": "scale", "frame": 0, "value": a, "easing": "sine-in-out"}})
    kc.append({"command": "keyframe_set", "input": {"clipId": pc["id"], "prop": "scale", "frame": pc["dur"] - 1, "value": b, "easing": "sine-in-out"}})
r = json.loads(txt(call("batch_edit", {"commands": kc, "label": "IMG_0421 slow push/pull"})))
print({k: r[k] for k in r if k != "results"})
plan.update({"outro_at": outro_at, "end": end, "total": total})
json.dump(plan, open(W + 'plan.json', 'w'), indent=0)
p = proj()
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
