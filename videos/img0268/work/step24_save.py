import json, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
print(txt(call("save_project", {})))
r = call("analyze_audio", {})
a = json.loads(txt(r))
while a.get("status") == "running":
    time.sleep(5)
    a = json.loads(txt(call("get_tool_result", {"call_id": a["call_id"]})))
print({k: a.get(k) for k in ("loudness_lufs", "peak_dbfs", "clipped_samples")})
p = json.loads(txt(call("get_project", {})))
print(p["timeline"]["name"], p["file"], p["unsaved_changes"], p["duration_seconds"])
