import base64, json, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})


def wait(r):
    while True:
        first = next((c.get("text", "") for c in r["content"] if c["type"] == "text"), "")
        try:
            st = json.loads(first)
        except ValueError:
            return r
        if not (isinstance(st, dict) and st.get("status") == "running"):
            return r
        time.sleep(5)
        r = call("get_tool_result", {"call_id": st["call_id"]})


for name, a, b in [("z1", 0.5, 20), ("z2", 20, 39)]:
    r = wait(call("get_contact_sheet", {"count": 12, "from_seconds": a, "to_seconds": b}))
    for x in r["content"]:
        if x["type"] == "image":
            open(W + name + ".png", "wb").write(base64.b64decode(x["data"]))
            print("saved", name)
