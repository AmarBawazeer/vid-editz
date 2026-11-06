import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
for name, a, b in [("z1", 0.5, 20), ("z2", 20, 39)]:
    for x in call("get_contact_sheet", {"count": 12, "from_seconds": a, "to_seconds": b})["content"]:
        if x["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(x["data"]))
a = json.loads(txt(call("analyze_audio", {})))
print(a["loudness_lufs"], a["peak_dbfs"], a["clipped_samples"])
print(txt(call("save_project", {})))
print(json.loads(txt(call("get_project", {})))["unsaved_changes"])
