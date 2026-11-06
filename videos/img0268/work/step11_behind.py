"""Step 11: giant words behind Abid. A 1080x1898 footage copy gets past Lumen 1.6.2's fractional matte bitrate on 9:16 clips."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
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


print(txt(call("import_media_file", {"paths": [os.path.abspath(W + 'IMG_0268_cutsrc.mp4')]}))[:100])
for name, tid in [("Cutout", "trk_cutout"), ("Behind", "trk_behind")]:
    call("track_add", {"id": tid, "kind": "video", "name": name})
p = json.loads(txt(call("get_project", {})))
names = [t["name"] for t in p["tracks"] if t["kind"] == "video"]
call("track_move", {"id": "trk_cutout", "index": names.index("Footage") - 1})
p = json.loads(txt(call("get_project", {})))
names = [t["name"] for t in p["tracks"] if t["kind"] == "video"]
call("track_move", {"id": "trk_behind", "index": names.index("Footage") - 1})
p = json.loads(txt(call("get_project", {})))
print([t["name"] for t in p["tracks"]])
src = next(m["id"] for m in p["media"] if m["name"].startswith("IMG_0268_cutsrc"))
info = {c["id"]: c for c in json.loads(txt(call("get_clip", {"clip_ids": ["foot_05", "foot_14"]})))["clips"]}
for cid, word, size in [("foot_05", "ABROAD", 236), ("foot_14", "NRI", 330)]:
    c = info[cid]
    new = "cut_" + cid
    print(txt(call("clip_add", {"id": new, "trackId": "trk_cutout", "kind": "video", "start": c["start"], "duration": c["duration"], "assetId": src, "inPoint": c["inPoint"], "name": "Cutout " + word,
                                "patch": {"transform": c["transform"]}, "mode": "free"}))[:80])
    print(txt(call("clip_copyAttributes", {"fromId": cid, "ids": [new], "include": ["transform"]}))[:80])
    t0 = time.time()
    r = wait(call("cut_out_subject", {"clip_id": new, "mode": "cutout", "subject": "person"}))
    print(cid, round(time.time() - t0), txt(r)[:300], flush=True)
    r = json.loads(txt(call("add_title", {"text": word, "at_seconds": (c["start"] + 6) / 30, "duration_seconds": (c["duration"] - 8) / 30, "preset": "headline", "track_id": "trk_behind"})))
    tid = r.get("clip_id") or r.get("id") or r.get("result")
    print(r)
    cur = json.loads(txt(call("get_clip", {"clip_ids": [tid]})))["clips"][0]
    t = dict(cur["text"]); t.update({"font": "archivo", "size": size, "weight": 900, "color": "#ffd21f", "letterSpacing": -2, "background": "transparent", "shadow": 0.4, "outline": None})
    tr = dict(cur["transform"]); tr.update({"x": -20, "y": -255, "scale": 1})
    print(txt(call("clip_update", {"ids": [tid], "patch": {"text": t, "transform": tr, "animation": {"in": {"preset": "fade", "duration": 8}, "out": {"preset": "fade", "duration": 5}}}}))[:80])
for name, s in [("b_abroad", 10.4), ("b_nri", 29.4)]:
    for c in call("get_frame", {"time_seconds": s, "width": 720})["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
