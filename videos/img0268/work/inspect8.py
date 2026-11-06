import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
print(txt(call("list_skills", {}))[:1800])
for s in ("text-behind-subject", "text-behind", "motion-design-craft", "short-form-editing", "short-form"):
    try:
        r = call("use_skill", {"name": s})
        if not r.get("isError"):
            print("=====", s)
            print(json.loads(txt(r)).get("instructions", "")[:4200])
    except Exception as e:
        print(s, e)
print(txt(call("list_catalog", {"section": "motion_presets"}))[:300])
