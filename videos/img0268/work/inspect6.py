import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
print(p["timeline"], p.get("file"), p.get("unsaved_changes"), p["duration_frames"])
print(txt(call("get_history", {"limit": 5})))
print(txt(call("list_catalog", {"section": "transitions"}))[:2500])
for t in p["tracks"]:
    if t["name"] in ("Footage", "B-roll"):
        print(t["name"], [(c["id"], c["start"], c["end"]) for c in t["clips"]])
