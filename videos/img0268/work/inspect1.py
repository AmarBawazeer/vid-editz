import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
r = call("get_media_frames", {"asset_id": "asset_qc4z6o4jxb", "count": 16, "width": 1400})
for c in r["content"]:
    if c["type"] == "image":
        open("videos/img0268/work/source_sheet.png", "wb").write(base64.b64decode(c["data"]))
    else:
        print(c["text"][:600])
r = call("get_clip", {"clip_ids": ["clip_n1ho2fyxkt"]})
print(r["content"][0]["text"][:1800])
