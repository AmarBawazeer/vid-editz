"""Step 7 (IMG_0357, after the user's edit that removed the HelmetOff B-roll):
1. cutouts re-made as HyperFrames alpha clips (Lumen drops VP9 alpha), 2. helmet graphic on its own track (footage transform copied),
3. new text-only P3, 4. captions track under the logo + 2-line hook caption, 5. helmet SFX, 6. save."""
import json, os, subprocess, sys, time
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
from lumen_call import call, rpc

W = 'videos/img0357/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
if p["name"] != "Felix Reel IMG_0357" or "IMG_0357" not in str(p["file"]):
    sys.exit("IMG_0357 is not the open project: " + str(p["name"]))
print("recent history:", [(x["label"], x["by"]) for x in json.loads(txt(call("get_history", {})))["undo"][:10]])
T = {t["name"]: t["id"] for t in p["tracks"]}
clips = {c["id"]: (t["name"], c) for t in p["tracks"] for c in t["clips"]}
foot_at = lambda f: next(c["id"] for t in p["tracks"] if t["name"] == "Footage" for c in t["clips"] if c["start"] <= f < c["start"] + c["duration"])


def render(html, name, dur):
    r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": name, "duration_seconds": round(dur, 4), "place": False, "wait_seconds": 15})))
    while str(r.get("status")) not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
    print(name, str(r)[:120], flush=True)
    return r["asset_ids"][0]


# 1. cutouts
import step5_cutout_hf as cut5                       # only its html() helper (guarded below)
for cid, folder, first, n in [("c57_CLARITY", "i1", 107, 75), ("c57_COMMON", "i2", 704, 51)]:
    if cid not in clips:
        print("skip", cid, "(not in timeline)"); continue
    old = clips[cid][1]
    aid = render(cut5.html(folder, first, n), "Cutout " + cid[4:], n / 30)
    call("clip_delete", {"ids": [cid], "ripple": False})
    call("clip_add", {"id": cid + "_hf", "trackId": T["Cutout"], "kind": "video", "start": old["start"], "duration": old["duration"], "assetId": aid,
                      "inPoint": 0, "name": "Cutout " + cid[4:], "mode": "free"})
    print(txt(call("clip_copyAttributes", {"fromId": foot_at(old["start"]), "ids": [cid + "_hf"], "include": ["transform", "color"]}))[:80])

# 2. helmet on its own track just above the Cutout track
subprocess.run([sys.executable, "-X", "utf8", W + "step6_helmet.py"], check=True)
h = open('videos/img0357/popups/Helmet/index.html', encoding='utf-8').read()
aid = render(h, "Helmet", 87 / 30)
if "Helmet" not in T:
    call("track_add", {"id": "t57_helmet", "kind": "video", "name": "Helmet"})
    names = [t["name"] for t in proj()["tracks"]]
    names.remove("Helmet")
    call("track_move", {"id": "t57_helmet", "index": names.index("Cutout")})
    T["Helmet"] = "t57_helmet"
call("clip_add", {"id": "h57_helmet", "trackId": T["Helmet"], "kind": "video", "start": 332, "duration": 87, "assetId": aid, "inPoint": 0, "name": "Helmet", "mode": "free"})
print(txt(call("clip_copyAttributes", {"fromId": foot_at(332), "ids": ["h57_helmet"], "include": ["transform"]}))[:80])

# 3. P3 text-only
import step3_popups as s3
gid, html, dur = s3.p3()
aid = render(html, gid, dur)
old = [cid for cid, (tn, c) in clips.items() if tn == "Pop-ups" and c.get("name") == gid]
if old:
    call("clip_delete", {"ids": old, "ripple": False})
g = s3.GX[gid]
call("clip_add", {"id": "p57_P3_v2", "trackId": T["Pop-ups"], "kind": "video", "start": g["start"], "duration": g["end"] - g["start"], "assetId": aid, "inPoint": 0, "name": gid, "mode": "free"})

# 4. captions: the imported subtitle track goes under the logo; empty duplicate removed; hook caption on two lines
p = proj()
caps = [t for t in p["tracks"] if t["name"] == "Captions"]
full = [t for t in caps if t["clips"]]; empty = [t for t in caps if not t["clips"]]
for t in empty:
    call("track_remove", {"id": t["id"]})
if full:
    names = [t["name"] for t in proj()["tracks"]]
    ct = full[0]["id"]; names.remove("Captions")
    call("track_move", {"id": ct, "index": names.index("Logo") + 1})
    for c in full[0]["clips"]:
        cc = json.loads(txt(call("get_clip", {"clip_ids": [c["id"]]})))["clips"][0]
        if cc["text"]["content"].startswith("Think it through"):
            t2 = dict(cc["text"]); t2.update({"content": "Think it through,\nand things get clear.", "size": 60, "lineHeight": 1.1})
            call("clip_update", {"ids": [c["id"]], "patch": {"text": t2}})

# 5. helmet SFX (timeline frames): clunk on landing, buckle click, whoosh when it is yanked off
meta = json.load(open(W + 'ids.json', encoding='utf-8')); A = meta["assets"]
land, off = 332 + round(0.717 * 30), 332 + round(2.167 * 30)
lane = next(t["id"] for t in proj()["tracks"] if t["name"] == "SFX 3")
for i, (f, fn, db, d) in enumerate([(land - 8, "whoosh_mixkit-1490.mp3", -24, 18), (land, "impact_mixkit-1143.mp3", -17, 30), (land + 11, "click_mixkit-1133.mp3", -14, 20),
                                     (off, "whoosh_mixkit-1489.mp3", -19, 30)]):
    call("clip_add", {"id": f"sfx57_h{i}", "trackId": lane, "kind": "audio", "start": f, "duration": d, "assetId": A[fn], "inPoint": 0, "name": fn.split("_")[0],
                      "patch": {"audio": {"volume": db, "fadeIn": 0, "fadeOut": 4, "enhance": False, "denoise": False}}, "mode": "free"})

p = proj()
print(p["duration_seconds"], [(t["name"], len(t["clips"])) for t in p["tracks"]])
print(txt(call("save_project", {}))[:200])
