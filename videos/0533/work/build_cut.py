"""Reel 0533: the base cut "Timeline 1" (silences removed) from work/IMG_0533_cfr30_v1.mov (CFR 30 copy of IMG_0533.MOV with the
cleaned -14 LUFS voice). One clip per kept piece (work/plan.json, source frames @30), V1+A1 together. Punch-ins: ZoomX/Y per piece."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
r, p, mp = connect("0533")
for k in ("colorScienceMode", "colorSpaceInput", "colorSpaceTimeline", "colorSpaceOutput", "inputDRT", "outputDRT", "hdrMasteringLuminanceMax", "timelineWorkingLuminance", "timelineWorkingLuminanceMode"):
    print(k, "=", p.GetSetting(k))
if "Timeline 1" in timelines(p):
    sys.exit("Timeline 1 already exists: not touching it")
B = bin_(mp, "0533 footage")
src = media(mp, os.path.join(HERE, "IMG_0533_cfr30_v1.mov"), B)
print("src", src.GetClipProperty("FPS"), src.GetClipProperty("Frames"), src.GetClipProperty("Resolution"), src.GetClipProperty("Input Color Space"))
mp.SetCurrentFolder(mp.GetRootFolder())
tl = mp.CreateEmptyTimeline("Timeline 1"); p.SetCurrentTimeline(tl)
P = json.load(open(os.path.join(HERE, "plan.json")))["pieces"]
for q in P:
    ok = mp.AppendToTimeline([{"mediaPoolItem": src, "startFrame": q["src_in"], "endFrame": q["src_out"]}])
    print(q["name"], bool(ok))
t0 = tl.GetStartFrame()
for it, q in zip(tl.GetItemListInTrack("video", 1), P):
    if q["zoom"] != 1:
        it.SetProperty("ZoomX", q["zoom"]); it.SetProperty("ZoomY", q["zoom"])
    print("V1", it.GetStart() - t0, it.GetEnd() - t0, it.GetLeftOffset(), it.GetProperty("ZoomX"))
print("A1", [(x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack("audio", 1)])
r.GetProjectManager().SaveProject()
