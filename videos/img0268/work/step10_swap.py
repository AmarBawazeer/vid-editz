"""Step 10: swap all pop-ups for the re-rendered wipes, then cut the subject out on the two hero clips."""
import json, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0268/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]


def wait(res):
    while True:
        try:
            st = json.loads(txt(res))
        except ValueError:
            return res
        if not (isinstance(st, dict) and st.get("status") == "running" and st.get("call_id")):
            return res
        time.sleep(5)
        res = call("get_tool_result", {"call_id": st["call_id"]})


p = json.loads(txt(call("get_project", {})))
tracks = {t["name"]: t for t in p["tracks"]}
cmds = []
for g in plan["gfx"]:
    old = next(c for c in tracks["Pop-ups"]["clips"] if c["name"] == g["id"])
    ms = [m["id"] for m in p["media"] if m["name"] == g["id"]]
    cmds.append({"command": "clip_delete", "input": {"ids": [old["id"]], "ripple": False}})
    cmds.append({"command": "clip_add", "input": {"id": "pop3_" + g["id"], "trackId": tracks["Pop-ups"]["id"], "kind": "video", "start": g["start"], "duration": g["end"] - g["start"],
                                                 "assetId": ms[-1], "inPoint": 0, "name": g["id"], "mode": "free"}})
    if len(ms) > 1:
        cmds.append({"command": "asset_remove", "input": {"ids": ms[:-1]}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Pop-ups with wipe reveals"})))
print(r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])

for cid, word in [("foot_05", "ABROAD"), ("foot_14", "NRI")]:
    t0 = time.time()
    r = wait(call("cut_out_subject", {"clip_id": cid, "mode": "text-behind", "subject": "person", "text": word}))
    print(cid, word, round(time.time() - t0), txt(r)[:500], flush=True)
p = json.loads(txt(call("get_project", {})))
print([(t["name"], t["id"], len(t["clips"])) for t in p["tracks"]])
print(p["duration_seconds"])
