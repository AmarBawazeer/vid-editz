"""Step 13: fix the behind words, then the live person circle (gold ring, name tag on the first) over place B-roll."""
import base64, json, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
tracks = {t["name"]: t for t in p["tracks"]}
for c in tracks["Behind"]["clips"]:
    cur = json.loads(txt(call("get_clip", {"clip_ids": [c["id"]]})))["clips"][0]
    word = cur["text"]["content"]
    t = dict(cur["text"]); t["size"] = 200 if word == "ABROAD" else 330
    tr = dict(cur["transform"]); tr.update({"x": 0, "y": -255 if word == "ABROAD" else -175})
    call("clip_update", {"ids": [c["id"]], "patch": {"text": t, "transform": tr}})

S = 0.62
CX, CY, D = 240, 1415, 400
FX, FY = 470, 800
ring_html = lambda dur, tag: f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }} svg {{ position: absolute; left: 0; top: 0; overflow: visible; }}
#n {{ position: absolute; left: 470px; top: 1400px; font: 800 44px Archivo; color: #fff; text-shadow: 0 2px 14px rgba(0,0,0,.8); }}
#r {{ position: absolute; left: 470px; top: 1456px; font: 600 26px Archivo; letter-spacing: .14em; text-transform: uppercase; color: #ffd21f; text-shadow: 0 2px 12px rgba(0,0,0,.85); }}
</style></head><body><div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0">
<svg width="1080" height="1920"><circle id="c" cx="{CX}" cy="{CY}" r="{D / 2}" fill="none" stroke="#ffd21f" stroke-width="9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 {CX} {CY})"/></svg>
{'<div id="n">Abid Razvi</div><div id="r">Managing Director</div>' if tag else ''}
</div><script>const tl = gsap.timeline({{ paused: true }});
tl.to("#c", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .5, ease: "power3.inOut" }}, 0);
{'''tl.fromTo("#n", { clipPath: "inset(-20% 104% -20% -2%)" }, { clipPath: "inset(-20% -2% -20% -2%)", duration: .5, ease: "expo.out" }, .25);
tl.fromTo("#r", { clipPath: "inset(-20% 104% -20% -2%)" }, { clipPath: "inset(-20% -2% -20% -2%)", duration: .5, ease: "power2.out" }, .4);
tl.to(["#n", "#r"], { opacity: 0, duration: .15, ease: "power2.in" }, ''' + f'{dur - .17:.2f}' + ');' if tag else ''}
tl.to("#c", {{ opacity: 0, duration: .15, ease: "power2.in" }}, {dur - .17:.2f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""

for name, tid in [("Face circle", "trk_face"), ("Circle ring", "trk_ring")]:
    call("track_add", {"id": tid, "kind": "video", "name": name})
p = json.loads(txt(call("get_project", {})))
idx = [t["name"] for t in p["tracks"] if t["kind"] == "video"].index("Pop-ups")
call("track_move", {"id": "trk_ring", "index": idx})
p = json.loads(txt(call("get_project", {})))
idx = [t["name"] for t in p["tracks"] if t["kind"] == "video"].index("Circle ring")
call("track_move", {"id": "trk_face", "index": idx + 1})
foot = json.loads(txt(call("get_clip", {"clip_ids": [f"foot_{i:02}" for i in (4, 8, 15, 16)]})))["clips"]
foot = {c["id"]: c for c in foot}
asset = foot["foot_04"]["assetId"]
tr = {"x": round(CX - 540 - (FX - 540) * S), "y": round(CY - 960 - (FY - 960) * S), "scale": S, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
aud = {"volume": -60, "fadeIn": 0, "fadeOut": 1, "enhance": False, "denoise": False}
anim = {"in": {"preset": "fade", "duration": 6}, "out": {"preset": "fade", "duration": 5}}
CIRC = [("C1", "foot_04", 235, 284), ("C3", "foot_08", 473, 534), ("C4", "foot_15", 911, 942), ("C5", "foot_16", 1033, 1091)]
for i, (cid, fid, a, b) in enumerate(CIRC):
    f = foot[fid]
    new = "face_" + cid
    print(txt(call("clip_add", {"id": new, "trackId": "trk_face", "kind": "video", "start": a, "duration": b - a, "assetId": asset, "inPoint": f["inPoint"] + a - f["start"], "name": "Face " + cid,
                                "patch": {"transform": tr, "audio": aud, "animation": anim}, "mode": "free"}))[:70])
    print(txt(call("mask_add", {"clipId": new, "mask": {"shape": "ellipse", "x": FX / 1080, "y": FY / 1920, "width": D / S / 1080, "height": D / S / 1920, "rotation": 0, "feather": 0, "roundness": 0, "invert": False, "opacity": 1}}))[:90])
    dur = (b - a) / 30
    r = json.loads(txt(call("render_hyperframes_html", {"html": ring_html(dur, i == 0), "name": "Ring " + cid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
    while r.get("status") not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
    print(txt(call("clip_add", {"id": "ring_" + cid, "trackId": "trk_ring", "kind": "video", "start": a, "duration": b - a, "assetId": r["asset_ids"][0], "inPoint": 0, "name": "Ring " + cid, "mode": "free"}))[:70], flush=True)
for name, s in [("k_c1", 8.7), ("k_c3", 16.9), ("k_c5", 35.5), ("k_ab", 10.4), ("k_nr", 29.4)]:
    for c in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
print([t["name"] for t in json.loads(txt(call("get_project", {})))["tracks"]])
