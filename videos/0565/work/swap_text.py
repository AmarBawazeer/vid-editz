"""Reel 0565: swap ONLY the clips on "Magazine text", "Magazine text (front)" and "Captions" for new renders, keeping each clip's
record position, length and in-point exactly as they are on the timeline now (the user may have nudged them). Nothing else is touched:
not the grade, not the hidden Backdrop track. usage (repo root): python -X utf8 videos/0565/work/swap_text.py ed_text_v3 ed_front_v3 ed_caps_v2"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(HERE, "..", "renders")
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
r, p, mp = connect("0565")
tl = timelines(p)["0565 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
NEW = {"Magazine text": sys.argv[1], "Magazine text (front)": sys.argv[2], "Captions": sys.argv[3]}
count = lambda: {(k, tl.GetTrackName(k, i)): len(tl.GetItemListInTrack(k, i) or []) for k in ("video", "audio") for i in range(1, tl.GetTrackCount(k) + 1)}
before = count(); B = bin_(mp, "0565 build")
for name, new in NEW.items():
    ti = next(i for i in range(1, tl.GetTrackCount("video") + 1) if tl.GetTrackName("video", i) == name)
    old = tl.GetItemListInTrack("video", ti) or []
    spots = [(x.GetStart() - t0, x.GetEnd() - x.GetStart(), x.GetLeftOffset()) for x in old]
    item = media(mp, os.path.abspath(os.path.join(RN, new + ".mov")), B)
    tl.DeleteClips(old, False)
    for rec, n, off in spots:
        mp.AppendToTimeline([{"mediaPoolItem": item, "startFrame": off, "endFrame": off + n, "trackIndex": ti, "recordFrame": t0 + rec}])
    now = [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0, x.GetLeftOffset()) for x in tl.GetItemListInTrack("video", ti) or []]
    print(name, len(spots), "->", len(now), "same spots:", [(a, b - a, c) for _, a, b, c in now] == spots)
after = count(); print("tracks changed in count:", {k: (before[k], after[k]) for k in before if before[k] != after[k]} or "none")
mp.SetCurrentFolder(mp.GetRootFolder()); print("saved", r.GetProjectManager().SaveProject())
