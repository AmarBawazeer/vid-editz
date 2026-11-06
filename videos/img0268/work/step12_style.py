import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
b = next(t for t in p["tracks"] if t["name"] == "Behind")["clips"]
for c in b:
    cur = json.loads(txt(call("get_clip", {"clip_ids": [c["id"]]})))["clips"][0]
    word = cur["text"]["content"]
    t = dict(cur["text"]); t.update({"font": "archivo", "size": 236 if word == "ABROAD" else 330, "weight": 900, "color": "#ffd21f", "letterSpacing": -0.02, "background": "transparent", "shadow": 0.4, "outline": None})
    tr = dict(cur["transform"]); tr.update({"x": -20, "y": -255, "scale": 1})
    print(txt(call("clip_update", {"ids": [c["id"]], "patch": {"text": t, "transform": tr, "animation": {"in": {"preset": "fade", "duration": 8}, "out": {"preset": "fade", "duration": 5}}}}))[:60])
for name, s in [("b_abroad", 10.4), ("b_nri", 29.4)]:
    for c in call("get_frame", {"time_seconds": s, "width": 720})["content"]:
        if c["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(c["data"]))
tools = rpc("tools/list", {})["result"]["tools"]
print(json.dumps(next(t for t in tools if t["name"] == "mask_add")["inputSchema"])[:900])
