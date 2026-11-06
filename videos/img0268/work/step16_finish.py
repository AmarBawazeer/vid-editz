import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
CX, CY, D, dur = 240, 1415, 400, 49 / 30
html = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }} svg {{ position: absolute; left: 0; top: 0; overflow: visible; }}
#n, #r {{ position: absolute; left: 468px; color: #fff; paint-order: stroke fill; -webkit-text-stroke: 6px #0b0b0b; }}
#n {{ top: 1396px; font: 800 46px Archivo; color: #ffd21f; }} #r {{ top: 1456px; font: 700 26px Archivo; letter-spacing: .12em; text-transform: uppercase; }}
</style></head><body><div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0">
<svg width="1080" height="1920"><circle id="c" cx="{CX}" cy="{CY}" r="{D / 2}" fill="none" stroke="#ffd21f" stroke-width="9" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 {CX} {CY})"/></svg>
<div id="n">Abid Razvi</div><div id="r">Managing Director</div>
</div><script>const tl = gsap.timeline({{ paused: true }});
tl.to("#c", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .5, ease: "power3.inOut" }}, 0);
tl.fromTo("#n", {{ clipPath: "inset(-30% 104% -30% -4%)" }}, {{ clipPath: "inset(-30% -4% -30% -4%)", duration: .5, ease: "expo.out" }}, .25);
tl.fromTo("#r", {{ clipPath: "inset(-30% 104% -30% -4%)" }}, {{ clipPath: "inset(-30% -4% -30% -4%)", duration: .5, ease: "power2.out" }}, .4);
tl.to(["#n", "#r", "#c"], {{ opacity: 0, duration: .15, ease: "power2.in" }}, {dur - .17:.2f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""
r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": "Ring C1", "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
while r.get("status") not in ("done", "completed", "error", "failed"):
    r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
old = json.loads(txt(call("get_clip", {"clip_ids": ["ring_C1"]})))["clips"][0]
cmds = [{"command": "clip_delete", "input": {"ids": ["ring_C1"], "ripple": False}},
        {"command": "clip_add", "input": {"id": "ring2_C1", "trackId": old["trackId"], "kind": "video", "start": old["start"], "duration": old["duration"], "assetId": r["asset_ids"][0], "inPoint": 0, "name": "Ring C1", "mode": "free"}},
        {"command": "asset_remove", "input": {"ids": [old["assetId"]]}}]
b = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Name tag readable"})))
print(b["applied"], b["failed"])
for name, a, z, n in [("full1", 0, 22, 16)]:
    res = call("get_contact_sheet", {"count": n, "from_seconds": a, "to_seconds": z})
    for x in res["content"]:
        if x["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(x["data"]))
for x in call("get_frame", {"time_seconds": 8.7, "width": 540})["content"]:
    if x["type"] == "image":
        open(W + "k_tag.png", "wb").write(base64.b64decode(x["data"]))
p = json.loads(txt(call("get_project", {})))
print(p["timeline"], p["duration_seconds"], [t["name"] for t in p["tracks"]])
print(txt(call("save_project", {})))
