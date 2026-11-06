"""Step 6: face circles (gold ring, name tag on the first), cover every cut, slow push/pull on footage, SFX, track order."""
import base64, json, math, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0336/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0336":
    sys.exit("wrong timeline open")
names = lambda: [t["name"] for t in json.loads(txt(call("get_project", {})))["tracks"] if t["kind"] == "video"]

# ---- tracks: Safe · Outro · Logo · Captions · Circle ring · Face circle · Pop-ups · B-roll · Footage
for name, tid in [("Face circle", "trk_face"), ("Circle ring", "trk_ring")]:
    if name not in names():
        call("track_add", {"id": tid, "kind": "video", "name": name})
cap_id = next(t["id"] for t in p["tracks"] if t["name"] == "Captions")
for tid, name, after in [(cap_id, "Captions", "Logo"), ("trk_ring", "Circle ring", "Captions"), ("trk_face", "Face circle", "Circle ring")]:
    n = names(); n.remove(name); call("track_move", {"id": tid, "index": n.index(after) + 1})
print(names())

# ---- face circles
S, CX, CY, D = 0.62, 240, 1415, 400
GRADE = json.load(open(W + "user_grade.json"))


def ring_html(dur, tag):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }} svg {{ position: absolute; left: 0; top: 0; overflow: visible; }}
#n, #r {{ position: absolute; left: 468px; color: #fff; paint-order: stroke fill; -webkit-text-stroke: 6px #0b0b0b; }}
#n {{ top: 1396px; font: 800 46px Archivo; color: #ffd21f; }} #r {{ top: 1456px; font: 700 26px Archivo; letter-spacing: .12em; text-transform: uppercase; }}
</style></head><body><div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0">
<svg width="1080" height="1920"><circle id="c" cx="{CX}" cy="{CY}" r="{D / 2}" fill="none" stroke="#ffd21f" stroke-width="9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 {CX} {CY})"/></svg>
{'<div id="n">Abid Razvi</div><div id="r">Managing Director</div>' if tag else ''}
</div><script>const tl = gsap.timeline({{ paused: true }});
tl.to("#c", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .5, ease: "power3.inOut" }}, 0);
{'''tl.fromTo("#n", { clipPath: "inset(-30% 104% -30% -4%)" }, { clipPath: "inset(-30% -4% -30% -4%)", duration: .5, ease: "expo.out" }, .25);
tl.fromTo("#r", { clipPath: "inset(-30% 104% -30% -4%)" }, { clipPath: "inset(-30% -4% -30% -4%)", duration: .5, ease: "power2.out" }, .4);''' if tag else ''}
tl.to(["#n", "#r", "#c"], {{ opacity: 0, duration: .15, ease: "power2.in" }}, {dur - .17:.2f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


foot = {c["id"]: c for c in json.loads(txt(call("get_clip", {"clip_ids": [f"foot_{i:02}" for i in range(1, 7)]})))["clips"]}
asset = foot["foot_01"]["assetId"]
aud = {"volume": -60, "fadeIn": 0, "fadeOut": 1, "enhance": False, "denoise": False}
anim = {"in": {"preset": "fade", "duration": 6}, "out": {"preset": "fade", "duration": 5}}
existing = {c["id"] for t in p["tracks"] for c in t["clips"]}
for i, (cid, fid, a, b, FX, FY) in enumerate([("C1", "foot_04", 214, 303, 575, 860), ("C2", "foot_06", 462, 515, 505, 855)]):
    tr = {"x": round(CX - 540 - (FX - 540) * S), "y": round(CY - 960 - (FY - 960) * S), "scale": S, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
    new = "face_" + cid
    if new in existing:
        continue
    f = foot[fid]
    call("clip_add", {"id": new, "trackId": "trk_face", "kind": "video", "start": a, "duration": b - a, "assetId": asset, "inPoint": f["inPoint"] + a - f["start"],
                      "name": "Face " + cid, "patch": {"transform": tr, "audio": aud, "animation": anim, "color": dict(GRADE, vignette=0)}, "mode": "free"})
    call("mask_add", {"clipId": new, "mask": {"shape": "ellipse", "x": FX / 1080, "y": FY / 1920, "width": D / S / 1080, "height": D / S / 1920, "rotation": 0,
                                              "feather": 0, "roundness": 0, "invert": False, "opacity": 1}})
    dur = (b - a) / 30
    r = json.loads(txt(call("render_hyperframes_html", {"html": ring_html(dur, i == 0), "name": "Ring " + cid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
    while r.get("status") not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
    print(txt(call("clip_add", {"id": "ring_" + cid, "trackId": "trk_ring", "kind": "video", "start": a, "duration": b - a, "assetId": r["asset_ids"][0], "inPoint": 0,
                                "name": "Ring " + cid, "mode": "free"}))[:60], flush=True)

# ---- cover every cut + slow push/pull
cmds = []
for i, (cid, c) in enumerate(sorted(foot.items())):
    s = c["transform"]["scale"]
    a, b = (s, round(s * 1.04, 3)) if i % 2 == 0 else (round(s * 1.04, 3), s)
    cmds.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "scale", "frame": 0, "value": a, "easing": "sine-in-out"}})
    cmds.append({"command": "keyframe_set", "input": {"clipId": cid, "prop": "scale", "frame": c["duration"] - 1, "value": b, "easing": "sine-in-out"}})
for cid, kind, d in [("foot_02", "zoom", 6), ("foot_03", "blur", 5), ("br_MistySunrise", "dissolve", 8), ("foot_06", "zoom", 5)]:
    cmds.append({"command": "clip_setTransition", "input": {"id": cid, "transition": {"kind": kind, "duration": d, "align": "center"}}})
# last caption ends where the outro starts
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
caps = next(t for t in json.loads(txt(call("get_project", {})))["tracks"] if t["name"] == "Captions")["clips"]
last = max(caps, key=lambda c: c["start"])
if last["end"] > plan["outro_at"]:
    cmds.append({"command": "clip_trim", "input": {"id": last["id"], "edge": "end", "frame": plan["outro_at"], "ripple": False}})

# ---- SFX (timeline seconds, file, dB, max length s)
ids = json.load(open(W + 'ids.json', encoding='utf-8'))
A, DUR = ids['assets'], ids['dur']
SFX = [(0.08, "whoosh_mixkit-1485.mp3", -18, 1), (0.36, "tick_mixkit-2568.mp3", -14, 1), (0.62, "tick_mixkit-2568.mp3", -16, 1),
       (1.30, "whoosh_mixkit-1490.mp3", -23, 1.1), (1.60, "click_mixkit-1133.mp3", -14, 1), (2.08, "click_mixkit-1133.mp3", -14, 1),
       (2.72, "tick_mixkit-2568.mp3", -13, 1), (2.88, "tick_mixkit-2568.mp3", -15, 1), (3.90, "whoosh_mixkit-1491.mp3", -21, 1.2),
       (5.38, "click_mixkit-1133.mp3", -16, 1), (5.88, "whoosh_mixkit-1492.mp3", -22, 1), (6.12, "impact_mixkit-1143.mp3", -22, 1.4),
       (6.56, "whoosh_mixkit-1485.mp3", -18, 1), (7.10, "whoosh_mixkit-1489.mp3", -21, 1.6), (7.66, "click_mixkit-1133.mp3", -18, 1),
       (8.66, "click_mixkit-1133.mp3", -14, 1), (9.98, "whoosh_mixkit-1490.mp3", -24, 1.1), (10.32, "tick_mixkit-2568.mp3", -15, 1),
       (12.88, "whoosh_mixkit-1485.mp3", -22, 1), (13.12, "tick_mixkit-2568.mp3", -13, 1), (13.30, "tick_mixkit-2568.mp3", -15, 1),
       (15.36, "whoosh_mixkit-1491.mp3", -20, 1.2), (15.58, "cinematic-impact_mixkit-2896.mp3", -25, 2.0),
       (plan["outro_at"] / 30, "whoosh_mixkit-1489.mp3", -20, 2)]
tracks = {t["name"]: t["id"] for t in json.loads(txt(call("get_project", {})))["tracks"]}
lanes = [tracks["Sound effects"], tracks["SFX 2"], tracks["SFX 3"]]
free = [0, 0, 0]
have = {c["id"] for n in ("Sound effects", "SFX 2", "SFX 3") for t in json.loads(txt(call("get_project", {})))["tracks"] if t["name"] == n for c in t["clips"]}
if not have:
    for i, (t, f, db, mx) in enumerate(SFX):
        at = round(t * 30)
        d = min(math.ceil(DUR[A[f]] * 30), round(mx * 30))
        k = next((j for j in range(3) if free[j] <= at), 2)
        cmds.append({"command": "clip_add", "input": {"id": f"sfx_{i:02}", "trackId": lanes[k], "kind": "audio", "start": at, "duration": d, "assetId": A[f], "inPoint": 0,
                                                     "name": f.split("_")[0], "patch": {"audio": {"volume": db, "fadeIn": 0, "fadeOut": 4, "enhance": False, "denoise": False}}, "mode": "free"}})
        free[k] = at + d
cmds.append({"command": "mix_update", "input": {"target": "master", "patch": {"limiter": {"ceiling": -1}}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover cuts, push/pull, SFX"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:4])
print("cut | top picture just before / at the cut")
for f in plan["cut_frames"]:
    tops = []
    for fr in (f - 1, f):
        c = json.loads(txt(call("get_clips_at", {"frame": fr})))["clips"]
        v = [x for x in c if x.get("kind") == "video" and x["track"] in ("B-roll", "Footage")]
        tops.append(v[0]["name"] if v else "?")
    print(f, tops)
for s in (7.6, 15.8):
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}c_{s}.png", "wb").write(base64.b64decode(x["data"]))
