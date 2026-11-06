import base64, json, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
reel = json.loads(txt(call("get_project", {})))["timeline"]["id"]
call("sequence_open", {"id": "seq_main"})
time.sleep(2)
call("sequence_open", {"id": reel})
time.sleep(2)
print(json.loads(txt(call("get_project", {})))["timeline"])
for i, s in enumerate([14.9, 7.0, 20.2, 26.0]):
    for x in call("get_frame", {"time_seconds": s, "width": 400})["content"]:
        if x["type"] == "image":
            open(f"{W}e_{i}.png", "wb").write(base64.b64decode(x["data"]))
print(txt(call("get_project", {}))[:0])
g = txt(call("graphics_report", {}))
print(g[:900])
