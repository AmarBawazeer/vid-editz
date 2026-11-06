"""Step 8 (user, 2026-11-04): the Dubai stock B-roll is replaced by the client's own Dubai-office photos, as taped paper prints over the
blurred office (HyperFrames comp B_DubaiOffice, step3_popups.b_dubai), and P6 moves up to make room. Also deletes the stray empty
timeline seq_0357 another session saved into this project. Needs Felix Reel IMG_0359.lumen open in Lumen (no MCP tool opens a file)."""
import base64, json, os, subprocess, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0359/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if not str(p.get("file", "")).endswith("Felix Reel IMG_0359.lumen"):
    sys.exit("open Felix Reel IMG_0359.lumen first; open now: " + str(p.get("file")))
try:
    print("stray timeline:", txt(call("sequence_delete", {"id": "seq_0357"}))[:80])
except SystemExit as e:
    print("seq_0357 not deleted:", e)
if p["timeline"]["name"] != "Felix Reel IMG_0359":
    call("sequence_open", {"id": "seq_main"})
p = json.loads(txt(call("get_project", {})))
assert p["timeline"]["name"] == "Felix Reel IMG_0359", p["timeline"]

py = sys.executable
subprocess.run([py, "-X", "utf8", W + "step3_popups.py", "P6_Dubai", "B_DubaiOffice"], check=True)
subprocess.run([py, "-X", "utf8", W + "step4_place.py", "P6_Dubai"], check=True)

pops = json.load(open(W + 'popups.json'))
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
br = next(b for b in plan["broll"] if b["id"] == "DUBAI")
GRADE = json.load(open(W + 'user_grade.json'))
p = json.loads(txt(call("get_project", {})))
track = next(t for t in p["tracks"] if t["name"] == "B-roll")
old = [c["id"] for c in track["clips"] if c["name"] in ("DUBAI", "Dubai office photos")]
oldc = json.loads(txt(call("get_clip", {"clip_ids": old})))["clips"] if old else []
cmds = [{"command": "clip_delete", "input": {"ids": old, "ripple": False}}] if old else []
cmds += [{"command": "asset_remove", "input": {"ids": [c["assetId"]]}} for c in oldc if c["assetId"] != pops["B_DubaiOffice"]]
cmds.append({"command": "clip_add", "input": {"id": f"br_DUBAIOFFICE_v{len(old)}", "trackId": track["id"], "kind": "video", "start": br["start"], "duration": br["end"] - br["start"],
                                             "assetId": pops["B_DubaiOffice"], "inPoint": 0, "name": "Dubai office photos", "mode": "free",
                                             "patch": {"color": dict(GRADE, saturation=20)}}})
cmds.append({"command": "clip_setTransition", "input": {"id": f"br_DUBAIOFFICE_v{len(old)}", "transition": {"kind": "zoom", "duration": 6, "align": "center"}}})
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Dubai office photos instead of stock Dubai"})))
print("swap", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
subprocess.run([py, "-X", "utf8", W + "look.py", "dubai", "11.7", "12.4", "12.8", "13.6", "14.6", "15.1"], check=True)
