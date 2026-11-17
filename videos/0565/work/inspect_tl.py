"""Reel 0565: print every track of "0565 Edit" (enabled state, clips with record frames and in-points) without changing anything."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, timelines
r, p, mp = connect("0565")
tl = timelines(p)["0565 Edit"]; t0 = tl.GetStartFrame()
for kind in ("video", "audio"):
    for i in range(1, tl.GetTrackCount(kind) + 1):
        its = tl.GetItemListInTrack(kind, i) or []
        print(kind, i, tl.GetTrackName(kind, i), "ENABLED" if tl.GetIsTrackEnabled(kind, i) else "OFF",
              [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0, x.GetLeftOffset(), "" if x.GetClipEnabled() else "clip-off") for x in its][:6], len(its))
