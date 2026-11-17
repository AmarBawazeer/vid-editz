"""Reel 0534 cinematic look: one CDL on node 1 of every footage-type clip (Footage, Camera, B-roll A/B) so it stays editable in
the Color page: deeper blacks, a touch more contrast, warm highlights / cooler shadows. `python -X utf8 cine_look.py reset` undoes it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, timelines
r, p, mp = connect("0534")
tl = timelines(p)["0534 Edit"]; p.SetCurrentTimeline(tl)
LOOK = {"NodeIndex": "1", "Slope": "1.04 1.01 0.98", "Offset": "-0.060 -0.056 -0.046", "Power": "1.14 1.14 1.14", "Saturation": "1.06"}
if "reset" in sys.argv:
    LOOK = {"NodeIndex": "1", "Slope": "1 1 1", "Offset": "0 0 0", "Power": "1 1 1", "Saturation": "1"}
for i in range(1, tl.GetTrackCount("video") + 1):
    if tl.GetTrackName("video", i) in ("Footage", "Camera", "B-roll A", "B-roll B"):
        for it in tl.GetItemListInTrack("video", i) or []:
            print(tl.GetTrackName("video", i), it.GetName(), it.SetCDL(LOOK))
r.GetProjectManager().SaveProject()
