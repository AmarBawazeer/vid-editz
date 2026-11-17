"""Reel 0562: swap ONLY the two SFX beds on "0562 Edit" (nothing else is touched). usage: python -X utf8 videos/0562/work/swap_sfx.py <ver>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
r, p, mp = connect("0562"); V = sys.argv[1]
tl = timelines(p)["0562 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
count = lambda: {(k, tl.GetTrackName(k, i)): len(tl.GetItemListInTrack(k, i) or []) for k in ("video", "audio") for i in range(1, tl.GetTrackCount(k) + 1)}
before = count(); B = bin_(mp, "0562 build")
for name, f in [("SFX transitions", f"r0562_sfx_transitions_v{V}.wav"), ("SFX graphics", f"r0562_sfx_graphics_v{V}.wav")]:
    ti = next(i for i in range(1, tl.GetTrackCount("audio") + 1) if tl.GetTrackName("audio", i) == name)
    old = tl.GetItemListInTrack("audio", ti) or []
    if old: tl.DeleteClips(old, False)
    it = media(mp, os.path.abspath(os.path.join(HERE, "..", "audio", f)), B)
    mp.AppendToTimeline([{"mediaPoolItem": it, "startFrame": 0, "endFrame": 1529, "trackIndex": ti, "recordFrame": t0, "mediaType": 2}])
    print(name, [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack("audio", ti) or []])
after = count(); print("tracks changed in count:", {k: (before[k], after[k]) for k in before if before[k] != after[k]} or "none")
mp.SetCurrentFolder(mp.GetRootFolder()); print("saved", r.GetProjectManager().SaveProject())
