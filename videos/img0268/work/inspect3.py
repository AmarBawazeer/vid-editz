import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
print(call("list_timelines", {})["content"][0]["text"])
print(call("get_history", {"limit": 10})["content"][0]["text"])
p = json.loads(call("get_project", {})["content"][0]["text"])
print(p.get("name"), p.get("file"), p["timeline"], p["duration_frames"], [(t["name"], len(t["clips"])) for t in p["tracks"]], [m["name"] for m in p["media"]])
