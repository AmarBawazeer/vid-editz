"""Step 6: B-roll (graded), face circles (gold ring, name tag on the first), cover every cut, slow push/pull on footage (+ the ATTITUDE
cutouts, so the text-behind stays locked), collage SFX, track order. From videos/img0336/work/step6_finish.py."""
import base64, json, math, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0359/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
if p["timeline"]["name"] != "Felix Reel IMG_0359":
    sys.exit("wrong timeline open")
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
GRADE = json.load(open(W + "user_grade.json"))
behind = json.load(open(W + 'behind.json'))
names = lambda: [t["name"] for t in proj()["tracks"] if t["kind"] == "video"]
tid = lambda n: next(t["id"] for t in proj()["tracks"] if t["name"] == n)

# ---- B-roll (9:16 30 fps copies made from broll.json picks)
have = {os.path.basename(m.get("path", "")): m["id"] for m in p["media"] if m.get("path")}
need = [os.path.abspath(f"{W}broll/{b['id']}.mp4") for b in plan["broll"] if f"{b['id']}.mp4" not in have]
if need:
    print(txt(call("import_media_file", {"paths": need}))[:120])
media = {os.path.basename(m.get("path", "")): m["id"] for m in proj()["media"] if m.get("path")}
existing = {c["id"] for t in proj()["tracks"] for c in t["clips"]}
cmds = []
for b in plan["broll"]:
    if "br_" + b["id"] in existing:
        continue
    cmds.append({"command": "clip_add", "input": {"id": "br_" + b["id"], "trackId": tid("B-roll"), "kind": "video", "start": b["start"], "duration": b["end"] - b["start"],
                                                 "assetId": media[b["id"] + ".mp4"], "inPoint": 0, "name": b["id"], "mode": "free",
                                                 "patch": {"color": GRADE, "audio": {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}}}})
if cmds:
    r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "B-roll"})))
    print("broll", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])

# ---- tracks, top down: Safe · Outro · Logo · Circle ring · Face circle · Pop-ups · B-roll · Cutout 2 · Cutout · Behind · Footage
for name, t_id in [("Face circle", "trk_face"), ("Circle ring", "trk_ring")]:
    if name not in names():
        call("track_add", {"id": t_id, "kind": "video", "name": name})
order = ["Safe zone (hidden)", "Outro", "Logo", "Circle ring", "Face circle", "Pop-ups", "B-roll", "Cutout 2", "Cutout", "Behind", "Footage"]
for i, name in enumerate(order):
    if names().index(name) != i:
        call("track_move", {"id": tid(name), "index": i})
print(names())
assert names()[:len(order)] == order

# ---- face circles
S, CX, CY, D = 0.62, 240, 1415, 400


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


p = proj()
foot = {c["id"]: c for c in json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for t in p["tracks"] if t["name"] == "Footage" for c in t["clips"]]})))["clips"]}
asset = foot["foot_01"]["assetId"]
aud = {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}
anim = {"in": {"preset": "fade", "duration": 6}, "out": {"preset": "fade", "duration": 5}}
existing = {c["id"] for t in p["tracks"] for c in t["clips"]}
for i, cc in enumerate(plan["circles"]):
    cid, a, b = cc["id"], cc["start"], cc["end"]
    FX, FY = cc["face"][0], cc["face"][1] + 45          # centre on head and shoulders
    f = next(c for c in foot.values() if c["start"] <= a < c["start"] + c["duration"])
    assert b <= f["start"] + f["duration"], (cid, "circle crosses a cut")
    new = "face_" + cid
    if new in existing:
        continue
    tr = {"x": round(CX - 540 - (FX - 540) * S), "y": round(CY - 960 - (FY - 960) * S), "scale": S, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
    call("clip_add", {"id": new, "trackId": tid("Face circle"), "kind": "video", "start": a, "duration": b - a, "assetId": asset, "inPoint": f["inPoint"] + a - f["start"],
                      "name": "Face " + cid, "patch": {"transform": tr, "audio": aud, "animation": anim, "color": dict(GRADE, vignette=0)}, "mode": "free"})
    call("mask_add", {"clipId": new, "mask": {"shape": "ellipse", "x": FX / 1080, "y": FY / 1920, "width": D / S / 1080, "height": D / S / 1920, "rotation": 0,
                                              "feather": 0, "roundness": 0, "invert": False, "opacity": 1}})
    dur = (b - a) / 30
    r = json.loads(txt(call("render_hyperframes_html", {"html": ring_html(dur, i == 0), "name": "Ring " + cid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
    while r.get("status") not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
    print(txt(call("clip_add", {"id": "ring_" + cid, "trackId": tid("Circle ring"), "kind": "video", "start": a, "duration": b - a, "assetId": r["asset_ids"][0], "inPoint": 0,
                                "name": "Ring " + cid, "mode": "free"}))[:60], flush=True)

# ---- cover every cut + slow push/pull (the ATTITUDE cutouts copy their footage clip's push)
cmds = []
for i, (cid, c) in enumerate(sorted(foot.items())):
    s = c["transform"]["scale"]
    a, b = (s, round(s * 1.04, 3)) if i % 2 == 0 else (round(s * 1.04, 3), s)
    targets = [cid] + ([behind["cutout"], behind["cutout2"]] if cid == behind["foot"] else [])
    for t_ in targets:
        cmds.append({"command": "keyframe_set", "input": {"clipId": t_, "prop": "scale", "frame": 0, "value": a, "easing": "sine-in-out"}})
        cmds.append({"command": "keyframe_set", "input": {"clipId": t_, "prop": "scale", "frame": c["duration"] - 1, "value": b, "easing": "sine-in-out"}})
by_start = {c["start"]: cid for cid, c in foot.items()}
for start, kind, d in [(46, "zoom", 4), (56, "blur", 5), (471, "zoom", 5)]:
    cmds.append({"command": "clip_setTransition", "input": {"id": by_start[start], "transition": {"kind": kind, "duration": d, "align": "center"}}})
for cid, kind, d in [("br_TALK", "blur", 5), ("br_DUBAI", "zoom", 6), ("br_CITY", "dissolve", 8)]:
    cmds.append({"command": "clip_setTransition", "input": {"id": cid, "transition": {"kind": kind, "duration": d, "align": "center"}}})

# ---- SFX (timeline seconds, file, dB, max length s): paper slaps, tape, marker, pins; impacts on the big words; whooshes into B-roll
ids = json.load(open(W + 'ids.json', encoding='utf-8'))
A, DUR = ids['assets'], ids['dur']
SL, MV, SD, SC, TP = "paper-quick-slice_mixkit-2384.mp3", "paper-quick-movement_mixkit-2380.mp3", "paper-slide_mixkit-1530.mp3", "writing-scribble_mixkit-2369.mp3", "duct-tape_mixkit-3102.mp3"
CL, IM, CI = "click_mixkit-1133.mp3", "impact_mixkit-1143.mp3", "cinematic-impact_mixkit-2896.mp3"
SFX = [(0.05, MV, -17, 1), (0.10, IM, -21, 1.2), (0.22, TP, -24, .5), (1.00, SC, -22, .35),
       (2.03, SL, -18, .4), (2.20, SL, -18, .4), (2.47, SL, -18, .4), (2.55, SC, -23, .3), (2.70, "whoosh_mixkit-1485.mp3", -21, 1), (2.80, IM, -20, 1.2),
       (3.27, SL, -16, .4), (3.42, SL, -16, .4), (3.82, SD, -21, .6), (4.30, CL, -17, .5), (4.67, IM, -22, 1.2),
       (5.08, "whoosh_mixkit-1490.mp3", -23, 1), (5.53, SL, -16, .4), (5.62, CL, -19, .4), (5.82, CL, -19, .4), (5.98, CL, -19, .4),
       (6.37, SD, -21, .6), (7.05, IM, -20, 1.2), (7.35, SC, -23, .3), (8.83, SD, -22, .6), (9.03, SL, -17, .4),
       (9.63, CI, -24, 2.0), (10.12, IM, -22, 1.2), (10.22, MV, -18, .8), (11.10, SC, -23, .3),
       (11.55, "whoosh_mixkit-1491.mp3", -21, 1.2), (12.27, IM, -22, 1.2), (12.42, CL, -17, .4), (13.55, SD, -22, .6), (14.45, CL, -15, .4), (14.75, CL, -15, .4),
       (15.33, SL, -17, .4), (15.77, SC, -21, .4), (15.90, TP, -24, .5), (16.47, IM, -21, 1.2),
       (16.42, "whoosh_mixkit-1489.mp3", -22, 1.4), (16.82, SL, -17, .4), (17.10, IM, -22, 1.2), (17.75, MV, -18, .8), (18.17, CI, -23, 1.6),
       (18.88, SL, -18, .4), (19.25, SL, -18, .4), (19.40, TP, -24, .5), (20.17, SC, -22, .35), (20.55, SD, -23, .5),
       (21.63, IM, -20, 1.2), (21.75, SC, -22, .3), (21.76, "whoosh_mixkit-1490.mp3", -23, 1),
       (22.45, SD, -21, .6), (24.37, SD, -23, .4), (24.73, IM, -21, 1.2), (24.80, TP, -25, .5), (25.37, CI, -22, 2.0),
       (plan["outro_at"] / 30, "whoosh_mixkit-1489.mp3", -20, 2)]
tracks = {t["name"]: t["id"] for t in proj()["tracks"]}
lanes = [tracks["Sound effects"], tracks["SFX 2"], tracks["SFX 3"]]
free = [0, 0, 0]
have = {c["id"] for t in proj()["tracks"] if t["name"] in ("Sound effects", "SFX 2", "SFX 3") for c in t["clips"]}
if not have:
    for i, (t, f, db, mx) in enumerate(sorted(SFX)):
        at = round(t * 30)
        d = max(3, min(math.floor(DUR[A[f]] * 30), round(mx * 30)))
        k = next((j for j in range(3) if free[j] <= at), None)
        if k is None:
            print("no free SFX lane at", t, f); continue
        cmds.append({"command": "clip_add", "input": {"id": f"sfx_{i:02}", "trackId": lanes[k], "kind": "audio", "start": at, "duration": d, "assetId": A[f], "inPoint": 0,
                                                     "name": f.split("_")[0], "patch": {"audio": {"volume": db, "fadeIn": 0, "fadeOut": 3, "enhance": False, "denoise": False}}, "mode": "free"}})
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
        tops.append((v[0]["name"], round(v[0].get("transform", {}).get("scale", 0), 2)) if v else "?")
    print(f, tops)
