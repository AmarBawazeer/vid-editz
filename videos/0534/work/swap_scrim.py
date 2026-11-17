"""Reel 0534: swap the look overlay clip by track NAME (the user edits this timeline: never rebuild it).
History: cine_vignette_v2 (full vignette) -> bottom_scrim_v4 ("just bottom scrim it so the belly is hidden") -> bottom_vignette_v5
("the scrim is a bit too much, I liked the vignette for the bottom half, just don't do it to the top").
usage: python -X utf8 swap_scrim.py <file in renders/> "<new track name>" """
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
FILE, NEW = sys.argv[1], sys.argv[2]
OLD = ("Cine vignette", "Bottom scrim", "Bottom vignette")
r, p, mp = connect("0534")
tl = timelines(p)["0534 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
names = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
ti = next(names[n] for n in OLD if n in names)
before = {k: len(tl.GetItemListInTrack("video", i) or []) for k, i in names.items()}
old = tl.GetItemListInTrack("video", ti) or []
gone = {it.GetName() for it in old}
if old: tl.DeleteClips(old, False)
B = bin_(mp, "0534 build")
item = media(mp, os.path.abspath(os.path.join(HERE, "..", "renders", FILE)), B)
mp.AppendToTimeline([{"mediaPoolItem": item, "startFrame": 0, "endFrame": 1128, "trackIndex": ti, "recordFrame": t0, "mediaType": 1}])
tl.SetTrackName("video", ti, NEW)
for c in B.GetClipList() or []:
    if c.GetName() in gone and c.GetName() != FILE: mp.DeleteClips([c])
mp.SetCurrentFolder(mp.GetRootFolder())
for i in range(1, tl.GetTrackCount("video") + 1):
    n = tl.GetTrackName("video", i); k = len(tl.GetItemListInTrack("video", i) or [])
    print("video", i, n, k, "" if n == NEW or before.get(n) == k else "CHANGED!")
for i in range(1, tl.GetTrackCount("audio") + 1):
    print("audio", i, tl.GetTrackName("audio", i), len(tl.GetItemListInTrack("audio", i) or []))
r.GetProjectManager().SaveProject()
