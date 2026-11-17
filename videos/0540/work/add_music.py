"""Reel 0540: put the baked music bed on its own audio track "Music" (own AppendToTimeline call, unlinked); prints every track count."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
FILE = sys.argv[1]
r, p, mp = connect("0540")
tl = timelines(p)["0540 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
count = lambda: {(k, tl.GetTrackName(k, i)): len(tl.GetItemListInTrack(k, i) or []) for k in ("video", "audio") for i in range(1, tl.GetTrackCount(k) + 1)}
before = count()
names = {tl.GetTrackName("audio", i): i for i in range(1, tl.GetTrackCount("audio") + 1)}
if "Music" not in names:
    tl.AddTrack("audio", "stereo"); ti = tl.GetTrackCount("audio"); tl.SetTrackName("audio", ti, "Music")
else:
    ti = names["Music"]
    old = tl.GetItemListInTrack("audio", ti) or []
    if old: tl.DeleteClips(old, False)
B = bin_(mp, "0540 build")
item = media(mp, os.path.abspath(os.path.join(HERE, "..", "audio", FILE)), B)
n = int(float(item.GetClipProperty("Frames") or 1449))
got = mp.AppendToTimeline([{"mediaPoolItem": item, "startFrame": 0, "endFrame": min(n, 1449), "trackIndex": ti, "recordFrame": t0, "mediaType": 2}])
if got: tl.SetClipsLinked(got, False) if len(got) > 1 else None
mp.SetCurrentFolder(mp.GetRootFolder())
after = count()
for k, v in after.items():
    print(k, v, "" if k == ("audio", "Music") or before.get(k) == v else "CHANGED!")
print("music item", [(x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack("audio", ti) or []], "fps prop", item.GetClipProperty("FPS"))
r.GetProjectManager().SaveProject()
