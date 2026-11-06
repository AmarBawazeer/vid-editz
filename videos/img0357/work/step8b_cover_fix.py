"""Step 8b: cover fixes in the existing Cover timeline: hook word smaller + lower (behind the head), logo up, helmet graphics re-rendered."""
import base64, json, re, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
from lumen_call import call, rpc
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
tls = json.loads(txt(call("list_timelines", {})))["timelines"]
call("sequence_open", {"id": next(t["id"] for t in tls if t["name"] == "Cover")})
p = json.loads(txt(call("get_project", {}))); assert p["name"] == "Felix Reel IMG_0357" and p["timeline"]["name"] == "Cover"
clips = {c["name"]: c["id"] for t in p["tracks"] for c in t["clips"]}
c = json.loads(txt(call("get_clip", {"clip_ids": [clips["NO HELMET? (behind)"]]})))["clips"][0]
st = dict(c["text"]); st["size"] = 150; tr = dict(c["transform"]); tr["y"] = -372
call("clip_update", {"ids": [c["id"]], "patch": {"text": st, "transform": tr}})
lg = json.loads(txt(call("get_clip", {"clip_ids": [clips["Felix logo"]]})))["clips"][0]; t2 = dict(lg["transform"]); t2["y"] = -700
call("clip_update", {"ids": [lg["id"]], "patch": {"transform": t2}})
src = open('videos/img0357/work/step8_cover.py', encoding='utf-8').read()
block = src[src.index("import step6_helmet as h6"):src.index("os.makedirs('videos/img0357/popups/Cover'")]
import os; ns = {"base64": base64, "os": os, "sys": sys}; exec(block, ns)
html = ns["html"]; open('videos/img0357/popups/Cover/index.html', 'w', encoding='utf-8').write(html)
r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": "Cover graphics v2", "duration_seconds": 1, "place": False, "wait_seconds": 15})))
while str(r.get("status")) not in ("done", "completed", "error", "failed"):
    r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
ov = next(t["id"] for t in p["tracks"] if t["name"] == "Overlay")
call("clip_delete", {"ids": [clips["Cover graphics"]], "ripple": False})
call("clip_add", {"id": "cv_gfx2", "trackId": ov, "kind": "video", "start": 0, "duration": 30, "assetId": r["asset_ids"][0], "inPoint": 0, "name": "Cover graphics", "mode": "free"})
for x in call("get_frame", {"time_seconds": 0.5, "width": 540})["content"]:
    if x["type"] == "image": open('videos/img0357/work/cover_look.png', "wb").write(base64.b64decode(x["data"]))
print("ok")
