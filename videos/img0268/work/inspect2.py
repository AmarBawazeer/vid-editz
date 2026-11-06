import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
print(call("use_skill", {"name": "hyperframes-compositions"})["content"][0]["text"][:6500])
p = json.loads(call("get_project", {})["content"][0]["text"])
print(p["timeline"], p["duration_frames"])
for t in p["tracks"]:
    print(t["id"], t["name"], t["kind"], t.get("role"), t.get("locked"), [c["id"] for c in t["clips"]])
cid = next(t for t in p["tracks"] if t.get("role") == "main")["clips"][0]["id"]
print(call("get_clip", {"clip_ids": [cid]})["content"][0]["text"][:1500])
