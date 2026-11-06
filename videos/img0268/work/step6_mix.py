import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
cmds = [{"command": "clip_update", "input": {"ids": ["music"], "patch": {"audio": {"volume": -11, "fadeIn": 0, "fadeOut": 30, "enhance": False, "denoise": False}}}},
        {"command": "mix_update", "input": {"target": "master", "patch": {"limiter": {"ceiling": -1}}}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Music level, master limiter"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:2])
a = json.loads(txt(call("analyze_audio", {"per_track": True})))
print({k: a[k] for k in ("loudness_lufs", "peak_dbfs", "clipped_samples", "sound", "silences", "advice")})
print([(t["track"], t["loudness_lufs"], t["peak_dbfs"]) for t in a["tracks"] if t["loudness_lufs"] is not None])
b = json.loads(txt(call("analyze_audio", {"from_seconds": 39.4, "to_seconds": 44.8})))
print("outro", b["loudness_lufs"], b["peak_dbfs"])
