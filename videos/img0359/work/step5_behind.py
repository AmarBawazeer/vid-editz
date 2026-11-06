"""Step 5: ATTITUDE behind Abid (glass door, white wall behind his hair). A 1080x1898 footage copy (13.5-17.1 s source) gets past Lumen
1.6.2's fractional matte bitrate on 9:16. The cutout copies the footage clip's transform, grade and push keyframes."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0359/work/'
SRC0 = 13.5            # cutsrc starts at this source second
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
B = plan["behind"]
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]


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
if p["timeline"]["name"] != "Felix Reel IMG_0359":
    sys.exit("wrong timeline open")
if not any(m["name"].startswith("IMG_0359_cutsrc") for m in p["media"]):
    print(txt(call("import_media_file", {"paths": [os.path.abspath(W + 'IMG_0359_cutsrc_13.5.mp4')]}))[:100])
names = lambda: [t["name"] for t in json.loads(txt(call("get_project", {})))["tracks"] if t["kind"] == "video"]
for name, tid in [("Cutout", "trk_cutout"), ("Behind", "trk_behind")]:
    if name not in names():
        call("track_add", {"id": tid, "kind": "video", "name": name})
for tid, name in [("trk_cutout", "Cutout"), ("trk_behind", "Behind")]:   # want: ... Pop-ups · B-roll · Cutout · Behind · Footage
    n = names(); n.remove(name); call("track_move", {"id": tid, "index": n.index("Footage")})
print(names())
p = json.loads(txt(call("get_project", {})))
src = next(m["id"] for m in p["media"] if m["name"].startswith("IMG_0359_cutsrc"))
foot = next(c for t in p["tracks"] if t["name"] == "Footage" for c in t["clips"] if c["start"] <= B["start"] < c["start"] + c["duration"])
B = {"start": foot["start"], "end": foot["start"] + foot["duration"]}
c = json.loads(txt(call("get_clip", {"clip_ids": [foot["id"]]})))["clips"][0]
assert c["start"] == B["start"] and c["duration"] == B["end"] - B["start"], (c["start"], c["duration"], B)
inp = c["inPoint"] - round(SRC0 * 30)
print(txt(call("clip_add", {"id": "cut_attitude", "trackId": "trk_cutout", "kind": "video", "start": c["start"], "duration": c["duration"], "assetId": src,
                            "inPoint": inp, "name": "Cutout ATTITUDE", "patch": {"transform": c["transform"], "color": c.get("color"),
                                                                                 "audio": {"volume": -60, "fadeIn": 0, "fadeOut": 0, "enhance": False, "denoise": False}},
                            "mode": "free"}))[:80])
t0 = time.time()
r = wait(call("cut_out_subject", {"clip_id": "cut_attitude", "mode": "cutout", "subject": "person"}))
print("cutout", round(time.time() - t0), txt(r)[:300], flush=True)
r = json.loads(txt(call("add_title", {"text": "ATTITUDE", "at_seconds": B["start"] / 30, "duration_seconds": (B["end"] - B["start"]) / 30, "preset": "headline", "track_id": "trk_behind"})))
tid = r.get("clip_id") or r.get("id") or r.get("result")
cur = json.loads(txt(call("get_clip", {"clip_ids": [tid]})))["clips"][0]
t = dict(cur["text"]); t.update({"font": "archivo", "size": 210, "weight": 900, "color": "#ffd21f", "letterSpacing": -0.02, "background": "transparent", "shadow": 0.35,
                                 "outline": {"color": "#0b0b0b", "width": 0.05}})
tr = dict(cur["transform"]); tr.update({"x": 0, "y": -395, "scale": 1})
print(txt(call("clip_update", {"ids": [tid], "patch": {"name": "ATTITUDE (behind)", "text": t, "transform": tr,
                                                     "animation": {"in": {"preset": "fade", "duration": 4}, "out": {"preset": "fade", "duration": 5}}}}))[:80])
json.dump({"behind": tid, "cutout": "cut_attitude", "foot": foot["id"]}, open(W + 'behind.json', 'w'))
for s in (9.75, 10.5, 11.6):
    for x in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}b_{s}.png", "wb").write(base64.b64decode(x["data"]))
