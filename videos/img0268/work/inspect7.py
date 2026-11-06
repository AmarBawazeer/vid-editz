import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
tools = rpc("tools/list", {})["result"]["tools"]
for t in tools:
    if t["name"] in ("clip_setTransition",):
        print(json.dumps(t["inputSchema"])[:1500])
