"""Reel 0569: put the safe-zone guide back on the (disabled) "Safe zone" track; tidy_pool removed it because a disabled track counts as usage 0."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
r, p, mp = connect("0569")
tl = timelines(p)["0569 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
ti = next((i for i in range(1, tl.GetTrackCount("video") + 1) if tl.GetTrackName("video", i) == "Safe zone"), None)
if ti is None:                                   # Resolve drops an emptied top track: add it back on top
    tl.AddTrack("video"); ti = tl.GetTrackCount("video"); tl.SetTrackName("video", ti, "Safe zone")
it = media(mp, os.path.abspath("assets/reels_safe_zone_1080x1920.png"), bin_(mp, "0569 build"))
if not (tl.GetItemListInTrack("video", ti) or []):
    mp.AppendToTimeline([{"mediaPoolItem": it, "startFrame": 0, "endFrame": 150, "trackIndex": ti, "recordFrame": t0}])
tl.SetTrackEnable("video", ti, False)
print("Safe zone", "OFF" if not tl.GetIsTrackEnabled("video", ti) else "ON", [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack("video", ti)])
mp.SetCurrentFolder(mp.GetRootFolder()); print("saved", r.GetProjectManager().SaveProject())
