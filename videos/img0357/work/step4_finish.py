"""Step 4 (IMG_0357): pop-ups, captions, push/pull, text-behind (own isnet matte as a VP9-alpha cutout over an editable title),
face circles + gold rings, cut cover, SFX, limiter. Run once on the built timeline."""
import base64, json, math, os, sys, time
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
from lumen_call import call, rpc

W = 'videos/img0357/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
pops = json.load(open(W + 'popups.json'))
meta = json.load(open(W + 'ids.json', encoding='utf-8')); A, DUR = meta['assets'], meta['dur']
GRADE = json.load(open(W + 'user_grade.json'))
tl = __import__('plan').tl
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
if p["timeline"]["name"] != "Felix Reel IMG_0357":
    sys.exit("wrong timeline open")
T = {t["name"]: t["id"] for t in p["tracks"]}
foot = sorted([c for t in p["tracks"] if t["name"] == "Footage" for c in t["clips"]], key=lambda c: c["start"])
FD = {c["id"]: c for c in json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in foot]})))["clips"]}
at_start = lambda f: next(c for c in foot if c["start"] == f)["id"]


def batch(cmds, label):
    r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": label})))
    bad = [x for x in r.get("results", []) if not x.get("ok")]
    print(label, r.get("applied"), r.get("failed"), bad[:3], flush=True)
    return r


# ---- 1. pop-ups
cmds = [{"command": "clip_add", "input": {"id": "p57_" + g["id"], "trackId": T["Pop-ups"], "kind": "video", "start": g["start"],
                                         "duration": g["end"] - g["start"], "assetId": pops[g["id"]], "inPoint": 0, "name": g["id"], "mode": "free"}}
        for g in plan["gfx"]]
batch(cmds, "Place pop-ups")

# ---- 2. captions from the SRT, house style
print(txt(call("import_subtitles", {"path": os.path.abspath(W + 'IMG_0357_EN.srt'), "replace": True}))[:160])
p = proj()
cap = next(t for t in p["tracks"] if t["name"] == "Captions" or t.get("role") == "captions")
info = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in cap["clips"]]})))["clips"]
cmds = []
for c in info:
    t = dict(c["text"]); t.update({"font": "archivo", "size": 62, "weight": 800, "color": "#ffffff", "background": "transparent", "shadow": 0.25, "outline": {"color": "#0b0b0b", "width": 0.13}})
    tr = dict(c["transform"]); tr["y"] = 235
    cmds.append({"command": "clip_update", "input": {"ids": [c["id"]], "patch": {"text": t, "transform": tr}}})
batch(cmds, "Caption style")

# ---- 3. slow push/pull on every footage clip (4 %)
cmds = []
for i, c in enumerate(foot):
    s = FD[c["id"]]["transform"]["scale"]
    a, b = (s, round(s * 1.04, 3)) if i % 2 == 0 else (round(s * 1.04, 3), s)
    for fr, v in ((0, a), (c["duration"] - 1, b)):
        cmds.append({"command": "keyframe_set", "input": {"clipId": c["id"], "prop": "scale", "frame": fr, "value": v, "easing": "sine-in-out"}})
batch(cmds, "Footage push/pull")

# ---- 4. text behind the speaker: cutout clip (same transform + keyframes + grade as the footage) over a title on Behind
BEH = [("CLARITY", "cut_CLARITY.webm", at_start(0), 0, 72, -190, 236, "CLARITY"),
       ("COMMON SENSE", "cut_COMMONSENSE.webm", at_start(499), 499, 51, -250, 190, "COMMON\nSENSE")]
beh_ids = {}
for word, webm, fid, start, dur, y, size, text in BEH:
    cid = "c57_" + word.split()[0]
    call("clip_add", {"id": cid, "trackId": T["Cutout"], "kind": "video", "start": start, "duration": dur, "assetId": A[webm], "inPoint": 0,
                      "name": "Cutout " + word, "patch": {"audio": {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}}, "mode": "free"})
    print(txt(call("clip_copyAttributes", {"fromId": fid, "ids": [cid], "include": ["transform", "color"]}))[:100])
    t0 = 0.10 if start == 0 else 0.16
    r = json.loads(txt(call("add_title", {"text": text, "at_seconds": start / 30 + t0, "duration_seconds": dur / 30 - t0 - 0.03, "preset": "headline", "track_id": T["Behind"]})))
    tid = r.get("clip_id") or r.get("id") or r.get("result")
    cur = json.loads(txt(call("get_clip", {"clip_ids": [tid]})))["clips"][0]
    st = dict(cur["text"]); st.update({"font": "archivo", "size": size, "weight": 900, "color": "#0B1B33", "letterSpacing": -0.01, "lineHeight": 0.9,
                                      "background": "transparent", "shadow": 0.3, "outline": {"color": "#E3B04B", "width": 0.035}})
    tr = dict(cur["transform"]); tr.update({"x": 0, "y": y, "scale": 1})
    print(txt(call("clip_update", {"ids": [tid], "patch": {"name": word + " (behind)", "text": st, "transform": tr,
                                                          "animation": {"in": {"preset": "blur" if word == "CLARITY" else "rise", "duration": 14 if word == "CLARITY" else 8}, "out": {"preset": "fade", "duration": 5}}}}))[:100])
    beh_ids[word] = tid
json.dump(beh_ids, open(W + 'behind.json', 'w'))

# ---- 5. face circles + gold rings (name tag on the first)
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


FX, FY = 555, 1030          # head-and-shoulders centre in the 1080x1920 frame
aud = {"volume": -60, "fadeIn": 0, "fadeOut": 1, "enhance": False, "denoise": False}
anim = {"in": {"preset": "fade", "duration": 6}, "out": {"preset": "fade", "duration": 5}}
for i, c in enumerate(plan["circles"]):
    a, b = c["start"], c["end"]
    f = next(x for x in foot if x["start"] <= a < x["start"] + x["duration"])
    if b > f["start"] + f["duration"]:
        sys.exit(f"circle {c['id']} crosses a footage cut")
    fc = FD[f["id"]]
    tr = {"x": round(CX - 540 - (FX - 540) * S), "y": round(CY - 960 - (FY - 960) * S), "scale": S, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
    new = "face57_" + c["id"]
    call("clip_add", {"id": new, "trackId": T["Face circle"], "kind": "video", "start": a, "duration": b - a, "assetId": A["IMG_0357_h264.mp4"],
                      "inPoint": fc["inPoint"] + a - fc["start"], "name": "Face " + c["id"],
                      "patch": {"transform": tr, "audio": aud, "animation": anim, "color": dict(GRADE, vignette=0)}, "mode": "free"})
    call("mask_add", {"clipId": new, "mask": {"shape": "ellipse", "x": FX / 1080, "y": FY / 1920, "width": D / S / 1080, "height": D / S / 1920, "rotation": 0,
                                              "feather": 0, "roundness": 0, "invert": False, "opacity": 1}})
    dur = (b - a) / 30
    r = json.loads(txt(call("render_hyperframes_html", {"html": ring_html(dur, i == 0), "name": "Ring " + c["id"], "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
    while r.get("status") not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
    call("clip_add", {"id": "ring57_" + c["id"], "trackId": T["Circle ring"], "kind": "video", "start": a, "duration": b - a, "assetId": r["asset_ids"][0], "inPoint": 0,
                      "name": "Ring " + c["id"], "mode": "free"})
    print("circle", c["id"], a, b, flush=True)

# ---- 6. cover the visible cuts (the rest sit under B-roll), short varied transitions
cmds = []
for fstart, kind, d in [(75, "zoom", 6), (757, "blur", 5), (840, "zoom", 5)]:
    cmds.append({"command": "clip_setTransition", "input": {"id": at_start(fstart), "transition": {"kind": kind, "duration": d, "align": "center"}}})
cmds.append({"command": "clip_setTransition", "input": {"id": "b57_SunsetCity", "transition": {"kind": "dissolve", "duration": 8, "align": "center"}}})
caps = next(t for t in proj()["tracks"] if t["name"] == "Captions")["clips"]
for c in caps:
    if c["end"] > plan["outro_at"]:
        cmds.append({"command": "clip_trim", "input": {"id": c["id"], "edge": "end", "frame": plan["outro_at"], "ripple": False}})
batch(cmds, "Cover cuts")

# ---- 7. SFX (source second -> timeline), file, dB, max length s
S2 = lambda s: tl(s) / 30
SFX = [(0.05, "whoosh_mixkit-1485.mp3", -19, 1), (S2(6.62) - .08, "whoosh_mixkit-1490.mp3", -22, 1.1),
       (S2(7.25), "click_mixkit-1133.mp3", -15, 1), (S2(8.75), "click_mixkit-1133.mp3", -15, 1), (S2(10.85), "click_mixkit-1133.mp3", -14, 1),
       (S2(11.20) - .08, "whoosh_mixkit-1491.mp3", -21, 1.2), (S2(11.30), "monitor-beep_mixkit-918.mp3", -24, .5), (S2(13.50), "tick_mixkit-2568.mp3", -13, 1),
       (S2(13.85), "click_mixkit-1133.mp3", -10, 1), (S2(13.85), "impact_mixkit-1143.mp3", -24, 1.2), (S2(14.55), "whoosh_mixkit-1489.mp3", -21, 1.4),
       (S2(15.05), "monitor-beep_mixkit-918.mp3", -20, .6),
       (S2(16.40), "whoosh_mixkit-1492.mp3", -22, 1), (S2(18.62), "impact_mixkit-1143.mp3", -20, 1.4),
       (S2(20.57), "tick_mixkit-2568.mp3", -15, 1), (S2(20.77), "tick_mixkit-2568.mp3", -16, 1), (S2(20.97), "tick_mixkit-2568.mp3", -15, 1),
       (S2(21.17), "tick_mixkit-2568.mp3", -16, 1), (S2(21.37), "tick_mixkit-2568.mp3", -15, 1), (S2(21.95), "impact_mixkit-1143.mp3", -22, 1.2),
       (S2(23.48) + .1, "whoosh_mixkit-1485.mp3", -20, 1), (S2(26.10), "whoosh_mixkit-1490.mp3", -23, 1.1), (S2(27.40), "tick_mixkit-2568.mp3", -15, 1),
       (S2(29.16), "click_mixkit-1133.mp3", -15, 1), (S2(30.42), "tick_mixkit-2568.mp3", -14, 1), (S2(30.90), "tick_mixkit-2568.mp3", -16, 1),
       (S2(33.96), "whoosh_mixkit-1491.mp3", -26, 1.4), (S2(35.45), "whoosh_mixkit-1489.mp3", -21, 1), (S2(35.79), "cinematic-impact_mixkit-2896.mp3", -21, 2.0),
       (S2(38.72), "whoosh_mixkit-1492.mp3", -22, 1), (S2(39.62), "tick_mixkit-2568.mp3", -14, 1),
       (S2(41.19), "tick_mixkit-2568.mp3", -15, 1), (S2(41.64), "tick_mixkit-2568.mp3", -15, 1), (S2(42.24), "tick_mixkit-2568.mp3", -15, 1),
       (S2(42.69), "tick_mixkit-2568.mp3", -15, 1), (S2(43.25), "whoosh_mixkit-1485.mp3", -22, 1), (S2(43.95), "click_mixkit-1133.mp3", -15, 1),
       (plan["outro_at"] / 30, "whoosh_mixkit-1489.mp3", -20, 2)]
lanes = [T["Sound effects"], T["SFX 2"], T["SFX 3"]]
free = [0, 0, 0]; cmds = []
for i, (t, f, db, mx) in enumerate(sorted(SFX)):
    at = max(0, round(t * 30))
    d = min(math.ceil((DUR.get(A[f]) or mx) * 30), round(mx * 30))
    k = next((j for j in range(3) if free[j] <= at), 2)
    cmds.append({"command": "clip_add", "input": {"id": f"sfx57_{i:02}", "trackId": lanes[k], "kind": "audio", "start": at, "duration": d, "assetId": A[f], "inPoint": 0,
                                                 "name": f.split("_")[0], "patch": {"audio": {"volume": db, "fadeIn": 0, "fadeOut": 4, "enhance": False, "denoise": False}}, "mode": "free"}})
    free[k] = at + d
cmds.append({"command": "mix_update", "input": {"target": "master", "patch": {"limiter": {"ceiling": -1}}}})
batch(cmds, "SFX + limiter")

p = proj()
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
for s in (0.6, 1.6, 17.2, 17.8):
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}tb_{s}.png", "wb").write(base64.b64decode(x["data"]))
