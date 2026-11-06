"""Step 5: FELICITY behind Abid on the hook. A 1080x1898 footage copy gets past Lumen 1.6.2's fractional matte bitrate on 9:16."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
A, B = 3, 44   # frames: the word's span on the timeline (cutout covers 0..B+2)


def wait(res):
    while True:
        try:
            st = json.loads(txt(res))
        except ValueError:
            return res
        if not (isinstance(st, dict) and st.get("status") == "running" and st.get("call_id")):
            return res
        time.sleep(5)
        res = call("get_tool_result", {"call_id": st["call_id"]})


p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0332":
    sys.exit("wrong timeline open")
if not any(m["name"].startswith("IMG_0332_cutsrc") for m in p["media"]):
    print(txt(call("import_media_file", {"paths": [os.path.abspath(W + 'IMG_0332_cutsrc.mp4')]}))[:100])
names = lambda: [t["name"] for t in json.loads(txt(call("get_project", {})))["tracks"] if t["kind"] == "video"]
for name, tid in [("Cutout", "trk_cutout"), ("Behind", "trk_behind")]:
    if name not in names():
        call("track_add", {"id": tid, "kind": "video", "name": name})
# want: ... B-roll · Cutout · Behind · Footage
for tid, name in [("trk_cutout", "Cutout"), ("trk_behind", "Behind")]:
    n = names(); n.remove(name); call("track_move", {"id": tid, "index": n.index("Footage")})
print(names())
p = json.loads(txt(call("get_project", {})))
src = next(m["id"] for m in p["media"] if m["name"].startswith("IMG_0332_cutsrc"))
c = json.loads(txt(call("get_clip", {"clip_ids": ["foot_01"]})))["clips"][0]
print(txt(call("clip_add", {"id": "cut_foot_01", "trackId": "trk_cutout", "kind": "video", "start": 0, "duration": B + 2, "assetId": src, "inPoint": c["inPoint"],
                            "name": "Cutout FELICITY", "patch": {"transform": c["transform"]}, "mode": "free"}))[:80])
print(txt(call("clip_copyAttributes", {"fromId": "foot_01", "ids": ["cut_foot_01"], "include": ["transform"]}))[:80])
t0 = time.time()
r = wait(call("cut_out_subject", {"clip_id": "cut_foot_01", "mode": "cutout", "subject": "person"}))
print("cutout", round(time.time() - t0), txt(r)[:300], flush=True)
r = json.loads(txt(call("add_title", {"text": "FELICITY", "at_seconds": A / 30, "duration_seconds": (B - A) / 30, "preset": "headline", "track_id": "trk_behind"})))
tid = r.get("clip_id") or r.get("id") or r.get("result")
cur = json.loads(txt(call("get_clip", {"clip_ids": [tid]})))["clips"][0]
t = dict(cur["text"]); t.update({"font": "archivo", "size": 214, "weight": 900, "color": "#fff4d6", "letterSpacing": -3, "background": "transparent", "shadow": 0.35, "outline": None})
tr = dict(cur["transform"]); tr.update({"x": 0, "y": -350, "scale": 1})
print(txt(call("clip_update", {"ids": [tid], "patch": {"name": "FELICITY (behind)", "text": t, "transform": tr,
                                                     "animation": {"in": {"preset": "fade", "duration": 7}, "out": {"preset": "fade", "duration": 5}}}}))[:80])
json.dump({"behind": tid}, open(W + 'behind.json', 'w'))
for s in (0.5, 1.0, 1.35):
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}b_{s}.png", "wb").write(base64.b64decode(x["data"]))
