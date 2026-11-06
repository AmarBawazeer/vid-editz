import base64, json, sys
sys.path.insert(0, '../../../scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
names = lambda: [t["name"] for t in json.loads(txt(call("get_project", {})))["tracks"] if t["kind"] == "video"]
print(names())
call("track_move", {"id": "trk_face", "index": names().index("Pop-ups")})
print(names())
call("track_move", {"id": "trk_ring", "index": names().index("Face circle")})
print(names())
for name, s in [("k_c1", 8.7), ("k_c3", 16.9), ("k_c5", 35.5), ("k_ab", 10.4), ("k_nr", 29.4)]:
    for c in call("get_frame", {"time_seconds": s, "width": 540})["content"]:
        if c["type"] == "image":
            open(name + ".png", "wb").write(base64.b64decode(c["data"]))
