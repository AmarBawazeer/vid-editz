import base64, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
for i, s in enumerate([1.1, 3.8, 5.1, 7.7, 9.0, 11.6, 13.0, 15.6, 18.2, 20.8]):
    for x in call("get_frame", {"time_seconds": s, "width": 320})["content"]:
        if x["type"] == "image":
            open(f"{W}t_{i:02}.png", "wb").write(base64.b64decode(x["data"]))
r = call("get_contact_sheet", {"count": 8, "from_seconds": 0.5, "to_seconds": 21.5})
for x in r["content"]:
    if x["type"] == "image":
        open(W + "full1b.png", "wb").write(base64.b64decode(x["data"]))
