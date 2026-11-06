"""Step 8: tagline caption "Aa Jaiye, Le Lijiye" in gold; face circle + name tag moved from the (removed) drone stretch to the paving shot."""
import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0332":
    sys.exit("wrong timeline open")
T = {t["name"]: t for t in p["tracks"]}

# ---- tagline: native words, gold, a little bigger and heavier than the other captions, ends where the outro starts
caps = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in T["Captions"]["clips"]]})))["clips"]
tag = next(c for c in caps if "Lijiye" in c["text"]["content"])
t = dict(tag["text"]); t.update({"color": "#ffd21f", "size": 74, "weight": 900, "outline": {"color": "#0b0b0b", "width": 0.16}, "shadow": 0.35})
cmds = [{"command": "clip_update", "input": {"ids": [tag["id"]], "patch": {"name": "Tagline", "text": t,
                                                                           "animation": {"in": {"preset": "pop", "duration": 7}, "out": {"preset": "fade", "duration": 3}}}}}]
if tag["start"] + tag["duration"] > plan["outro_at"]:
    cmds.append({"command": "clip_trim", "input": {"id": tag["id"], "edge": "end", "frame": plan["outro_at"], "ripple": False}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Tagline caption"})))
if r["failed"]:   # preset name not accepted: fall back to fade
    cmds[0]["input"]["patch"]["animation"]["in"]["preset"] = "fade"
    r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Tagline caption"})))
print("tagline", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:2])

# ---- circle: C1 (was over the drone shot) goes; C2 on the paving shot gets the name tag
CX, CY, D = 240, 1415, 400
if not any(c["id"] == "ring_C1" for c in T["Circle ring"]["clips"]):
    print("circle already moved"); sys.exit()
c2 = json.loads(txt(call("get_clip", {"clip_ids": ["ring_C2"]})))["clips"][0]
dur = c2["duration"] / 30
html = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }} svg {{ position: absolute; left: 0; top: 0; overflow: visible; }}
#n, #r {{ position: absolute; left: 62px; color: #fff; paint-order: stroke fill; -webkit-text-stroke: 6px #0b0b0b; }}
#n {{ top: 1112px; font: 800 46px Archivo; color: #ffd21f; }} #r {{ top: 1168px; font: 700 26px Archivo; letter-spacing: .12em; text-transform: uppercase; }}
</style></head><body><div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0">
<svg width="1080" height="1920"><circle id="c" cx="{CX}" cy="{CY}" r="{D / 2}" fill="none" stroke="#ffd21f" stroke-width="9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 {CX} {CY})"/></svg>
<div id="n">Abid Razvi</div><div id="r">Managing Director</div>
</div><script>const tl = gsap.timeline({{ paused: true }});
tl.to("#c", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .45, ease: "power3.inOut" }}, 0);
tl.fromTo("#n", {{ clipPath: "inset(-30% 104% -30% -4%)" }}, {{ clipPath: "inset(-30% -4% -30% -4%)", duration: .45, ease: "expo.out" }}, .18);
tl.fromTo("#r", {{ clipPath: "inset(-30% 104% -30% -4%)" }}, {{ clipPath: "inset(-30% -4% -30% -4%)", duration: .45, ease: "power2.out" }}, .3);
tl.to(["#n", "#r", "#c"], {{ opacity: 0, duration: .15, ease: "power2.in" }}, {dur - .17:.2f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""
open('videos/img0332/popups/Ring_C2_tag.html', 'w', encoding='utf-8').write(html)
r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": "Ring C2", "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
while r.get("status") not in ("done", "completed", "error", "failed"):
    r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
c1 = json.loads(txt(call("get_clip", {"clip_ids": ["ring_C1"]})))["clips"][0]
cmds = [{"command": "clip_delete", "input": {"ids": ["face_C1", "ring_C1", "ring_C2"], "ripple": False}},
        {"command": "clip_add", "input": {"id": "ring2_C2", "trackId": c2["trackId"], "kind": "video", "start": c2["start"], "duration": c2["duration"],
                                          "assetId": r["asset_ids"][0], "inPoint": 0, "name": "Ring C2 + name", "mode": "free"}},
        {"command": "asset_remove", "input": {"ids": [c1["assetId"], c2["assetId"]]}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Circle + name tag on the paving shot"})))
print("circle", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:2])
for s in (4.8, 5.8, 6.9, 11.8, 17.2):
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}t_{s}.png", "wb").write(base64.b64decode(x["data"]))
print(txt(call("save_project", {}))[:120])
