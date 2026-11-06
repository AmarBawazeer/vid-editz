import base64, json, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
for s in (7.0, 14.9, 20.2):
    d = json.loads(txt(call("get_clips_at", {"time_seconds": s})))
    print(s, [(c["name"], round(c.get("source_seconds", 0), 2), c.get("transform", {}).get("scale")) for c in d["clips"] if c.get("track") in ("Footage",)])
print(txt(call("get_clip", {"clip_ids": ["foot_07"]}))[:500])
for i, s in enumerate([14.9, 7.0, 20.2, 26.0]):
    for x in call("get_frame", {"time_seconds": s, "width": 400})["content"]:
        if x["type"] == "image":
            open(f"{W}d_{i}.png", "wb").write(base64.b64decode(x["data"]))
    time.sleep(1)
