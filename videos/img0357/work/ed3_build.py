"""Editorial redesign of IMG_0357, step 3: build on the "Felix Reel IMG_0357 editorial" timeline (made by ed1_dup.py).
1. render the nine editorial pop-ups (popups_ed/*/index.html) and place them on the Pop-ups track;
2. editorial face-circle rings (thin gold ring + outer hairline, serif name tag on the first) on Circle ring;
3. the two text-behind titles restyled in Fraunces (editable Lumen titles);
4. captions restyled: small clean Geist, no outline;
5. a sparse SFX bed: a soft whoosh under each hero reveal, a shutter click on "one photo";
6. review frames into work/ed/chk_*.png. Usage: ed3_build.py [--pops] [--rings] [--text] [--sfx] [--frames] (default: all)"""
import base64, json, math, os, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
from lumen_call import call, rpc
import editorial_mg as E

W = 'videos/img0357/work/'; ED = W + 'ed/'; POP = 'videos/img0357/popups_ed/'
NAME = "Felix Reel IMG_0357 editorial"
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
meta = json.load(open(W + 'ids.json', encoding='utf-8')); A, DUR = meta['assets'], meta['dur']
tl = __import__('plan').tl
steps = [a for a in sys.argv[1:] if a.startswith("--")] or ["--pops", "--rings", "--text", "--sfx", "--frames"]

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "ed", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
if p["name"] != "Felix Reel IMG_0357":
    sys.exit("IMG_0357 is not the open project: " + str(p["name"]))
if p["timeline"]["name"] != NAME:
    tls = json.loads(txt(call("list_timelines", {})))["timelines"]
    call("sequence_open", {"id": next(t["id"] for t in tls if t["name"] == NAME)}); p = proj()
assert p["timeline"]["name"] == NAME
T = {t["name"]: t["id"] for t in p["tracks"]}
clips = {c["id"]: (t["name"], c) for t in p["tracks"] for c in t["clips"]}


def batch(cmds, label):
    r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": label})))
    bad = [x for x in r.get("results", []) if not x.get("ok")]
    print(label, r.get("applied"), r.get("failed"), bad[:3], flush=True)
    return r


def render(html, name, dur):
    r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": name, "duration_seconds": round(dur, 4), "place": False, "wait_seconds": 15})))
    while str(r.get("status")) not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
    if "asset_ids" not in r:
        sys.exit(f"render failed for {name}: {str(r)[:300]}")
    print("rendered", name, flush=True)
    return r["asset_ids"][0]


def clear(track, prefix=None):
    ids = [c["id"] for cid, (tn, c) in clips.items() if tn == track and (prefix is None or c["name"].startswith(prefix))]
    if ids:
        call("clip_delete", {"ids": ids, "ripple": False})
    return ids


# ---- 1. pop-ups
if "--pops" in steps:
    clear("Pop-ups")
    pops = {}
    for g in plan["gfx"]:
        html = open(f"{POP}{g['id']}/index.html", encoding="utf-8").read()
        pops[g["id"]] = render(html, g["id"] + " (ed)", (g["end"] - g["start"]) / 30)
    json.dump(pops, open(ED + 'popups.json', 'w'), indent=1)
    batch([{"command": "clip_add", "input": {"id": "ped_" + g["id"], "trackId": T["Pop-ups"], "kind": "video", "start": g["start"], "duration": g["end"] - g["start"],
                                              "assetId": pops[g["id"]], "inPoint": 0, "name": g["id"], "mode": "free"}} for g in plan["gfx"]], "Place editorial pop-ups")

# ---- 2. rings
CX, CY, R = 240, 1415, 200


def ring_html(dur, tag):
    body = f"""<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><g id="rg"></g></svg>
{E.line("n", "h", "Abid Razvi", 1346, 46, left=472) + E.label("r", "Managing Director", 1420, 24, "gold", left=472) if tag else ""}"""
    js = f"""const ring = el("circle", {{ cx: {CX}, cy: {CY}, r: {R}, fill: "none", stroke: GD, "stroke-width": 3, pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1, transform: "rotate(-90 {CX} {CY})" }}, document.querySelector("#rg"));
tl.to(ring, {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .9, ease: DRAW }}, 0);
const outer = el("circle", {{ cx: {CX}, cy: {CY}, r: {R + 18}, fill: "none", stroke: GD, "stroke-width": 1.2, opacity: 0 }}, document.querySelector("#rg"));
tl.to(outer, {{ opacity: .55, duration: .6, ease: SUP }}, .5);
{'reveal("#n", .35, .8); rule(472, 650, 1410, .7, .6, "left"); trackIn("#r", .85, .8);' if tag else ''}
tl.to([ring, outer{', "#n", "#r"' if tag else ''}], {{ opacity: 0, duration: .3, ease: EX }}, {dur - .32:.2f});"""
    return E.page(body, js, dur)


if "--rings" in steps:
    clear("Circle ring")
    for i, c in enumerate(plan["circles"]):
        dur = (c["end"] - c["start"]) / 30
        aid = render(ring_html(dur, i == 0), "Ring " + c["id"] + " (ed)", dur)
        call("clip_add", {"id": "ringed_" + c["id"], "trackId": T["Circle ring"], "kind": "video", "start": c["start"], "duration": c["end"] - c["start"], "assetId": aid,
                          "inPoint": 0, "name": "Ring " + c["id"], "mode": "free"})

# ---- 3. text-behind titles + captions
if "--text" in steps:
    beh = [c for cid, (tn, c) in clips.items() if tn == "Behind"]
    info = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in beh]})))["clips"]
    cmds = []
    for c in info:
        word = c["text"]["content"]
        size = 236 if word == "CLARITY" else 190
        t = dict(c["text"]); t.update({"font": "fraunces", "size": size, "weight": 500, "color": "#FBF3E2", "letterSpacing": 0.04, "lineHeight": 0.95,
                                       "uppercase": True, "background": "transparent", "shadow": 0.35, "outline": {"color": "#E3B04B", "width": 0}})
        cmds.append({"command": "clip_update", "input": {"ids": [c["id"]], "patch": {"text": t, "animation": {"in": {"preset": "blur", "duration": 12}, "out": {"preset": "fade", "duration": 5}}}}})
    caps = [c for cid, (tn, c) in clips.items() if tn == "Captions"]
    info = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in caps]})))["clips"]
    for c in info:
        t = dict(c["text"]); t.update({"font": "sans", "size": 46, "weight": 500, "color": "#FBF3E2", "letterSpacing": 0.01, "lineHeight": 1.2, "background": "transparent",
                                       "shadow": 0.5, "outline": {"color": "#0b0b0b", "width": 0}})
        tr = dict(c["transform"]); tr["y"] = 235
        cmds.append({"command": "clip_update", "input": {"ids": [c["id"]], "patch": {"text": t, "transform": tr, "animation": {"in": {"preset": "fade", "duration": 4}, "out": {"preset": "fade", "duration": 4}}}}})
    batch(cmds, "Editorial titles + captions")

# ---- 4. SFX: (source second, file, dB, max s)
if "--sfx" in steps:
    S2 = lambda s: tl(s) / 30
    soft = "whoosh_mixkit-1491.mp3"
    SFX = [(0.08, "whoosh_mixkit-1489.mp3", -23, 1.2), (S2(23.48) + .12, "whoosh_mixkit-1489.mp3", -23, 1.2)]
    for s in (7.45, 9.45, 13.62, 17.85, 20.25, 21.40, 26.05, 28.95, 30.25, 34.05, 35.62, 39.05, 40.90, 43.30):
        SFX.append((S2(s) - .06, soft, -26, 1.1))
    SFX += [(S2(13.82), "click_mixkit-1133.mp3", -17, 1), (S2(41.55), "whoosh_mixkit-1485.mp3", -27, 1.2), (plan["outro_at"] / 30, "whoosh_mixkit-1489.mp3", -21, 2)]
    lanes = [T["Sound effects"], T["SFX 2"], T["SFX 3"]]; free = [0, 0, 0]; cmds = []
    for i, (t, f, db, mx) in enumerate(sorted(SFX)):
        at = max(0, round(t * 30)); d = min(math.ceil((DUR.get(A[f]) or mx) * 30), round(mx * 30))
        k = next((j for j in range(3) if free[j] <= at), 2)
        cmds.append({"command": "clip_add", "input": {"id": f"sfxed_{i:02}", "trackId": lanes[k], "kind": "audio", "start": at, "duration": d, "assetId": A[f], "inPoint": 0,
                                                     "name": f.split("_")[0], "patch": {"audio": {"volume": db, "fadeIn": 0, "fadeOut": 4, "enhance": False, "denoise": False}}, "mode": "free"}})
        free[k] = at + d
    batch(cmds, "Editorial SFX")

# ---- 5. frames
if "--frames" in steps:
    for s in (1.0, 3.6, 5.6, 9.8, 13.5, 16.0, 17.3, 20.0, 23.0, 27.4, 30.6, 34.6):
        for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
            if x["type"] == "image":
                open(f"{ED}chk_{s:05.1f}.png", "wb").write(base64.b64decode(x["data"]))
    print("frames saved")
