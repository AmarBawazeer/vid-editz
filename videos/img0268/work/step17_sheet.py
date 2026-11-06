import base64, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
r = call("get_contact_sheet", {"count": 16, "from_seconds": 0.5, "to_seconds": 21.5})
for x in r["content"]:
    if x["type"] == "image":
        open("videos/img0268/work/full1.png", "wb").write(base64.b64decode(x["data"]))
        print("saved")
    else:
        print(x["text"][:300])
