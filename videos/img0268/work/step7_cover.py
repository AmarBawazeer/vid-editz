"""Step 7: editable Cover timeline in the same project, saved as 1080x1920 + 1080x1440 grid PNG, then back to the reel."""
import base64, json, os, subprocess, sys, time
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0268/work')
from lumen_call import call, rpc

ffmpeg = sys.argv[1]
OUT = 'videos/img0268/'
F = 'videos/dilse-popups/assets/fonts/'
b64 = lambda n: base64.b64encode(open(F + n, 'rb').read()).decode()
html = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
@font-face {{ font-family: L; src: url(data:font/ttf;base64,{b64('LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: S; src: url(data:font/ttf;base64,{b64('LeagueSpartan-Black.ttf')}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
div.t {{ position: absolute; left: 60px; width: 960px; text-align: center; paint-order: stroke fill; -webkit-text-stroke: 11px #0b0b0b; text-shadow: 0 8px 26px rgba(0,0,0,.6); }}
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<div class="t" style="top:300px;font:italic 74px L;color:#fff4d6;-webkit-text-stroke-width:8px">NRIs, Hyderabad needs</div>
<div class="t" style="top:405px;font:178px S;color:#ffd21f;line-height:1">2 THINGS</div>
<div class="t" style="top:585px;font:italic 70px L;color:#ffd21f;-webkit-text-stroke-width:8px">that you already do</div>
</div><script>const tl = gsap.timeline({{ paused: true }}); tl.to({{}}, {{ duration: 1 }}, 0); window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""
open(OUT + 'popups/Cover.html', 'w', encoding='utf-8').write(html)
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
reel = p["timeline"]["id"]
if p["timeline"]["name"] != "Felix Reel IMG_0268":
    sys.exit("wrong timeline open")
media = {m["name"]: m["id"] for m in p["media"]}
r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": "Cover text", "duration_seconds": 1, "place": False, "wait_seconds": 15})))
while r.get("status") not in ("done", "completed", "error", "failed"):
    r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
print(r)
cover_asset = r["asset_ids"][0]
print(txt(call("sequence_create", {"id": "seq_cover", "name": "Cover", "open": True})))
p2 = json.loads(txt(call("get_project", {})))
print([(t["name"], t["id"]) for t in p2["tracks"]])
main = next(t["id"] for t in p2["tracks"] if t.get("role") == "main" or t["name"] == "Main")
other = next((t["id"] for t in p2["tracks"] if t["kind"] == "video" and t["id"] != main), None)
s = 1.38
tr = {"x": round(70 * (s - 1)), "y": round(160 * (s - 1)), "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
cmds = [{"command": "track_add", "input": {"id": "cov_logo", "kind": "video", "name": "Logo"}},
        {"command": "track_add", "input": {"id": "cov_text", "kind": "video", "name": "Text"}},
        {"command": "clip_add", "input": {"id": "cov_foot", "trackId": main, "kind": "video", "start": 0, "duration": 30, "assetId": media["IMG_0268"], "inPoint": 1485, "name": "Frame", "patch": {"transform": tr}, "mode": "free"}},
        {"command": "clip_add", "input": {"id": "cov_txt", "trackId": "cov_text", "kind": "video", "start": 0, "duration": 30, "assetId": cover_asset, "inPoint": 0, "name": "Cover text", "mode": "free"}}]
logo = next(v for k, v in media.items() if "GOLD BLACK" in k)
cmds.append({"command": "clip_add", "input": {"id": "cov_lg", "trackId": "cov_logo", "kind": "image", "start": 0, "duration": 30, "assetId": logo, "inPoint": 0, "name": "Felix logo",
                                             "patch": {"transform": dict(tr, x=315, y=-640, scale=0.33)}, "mode": "free"}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover timeline"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
for c in call("get_frame", {"frame": 10, "width": 1080})["content"]:
    if c["type"] == "image":
        open(OUT + 'cover_1080x1920.png', 'wb').write(base64.b64decode(c["data"]))
subprocess.run([ffmpeg, "-v", "error", "-y", "-i", OUT + 'cover_1080x1920.png', "-vf", "scale=1080:1920,crop=1080:1440:0:240", OUT + 'cover_grid_1080x1440.png'], check=True)
print(txt(call("sequence_open", {"id": reel})))
print(txt(call("seek", {"seconds": 0})))
print(json.loads(txt(call("get_project", {})))["timeline"])
