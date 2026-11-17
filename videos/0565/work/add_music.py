"""Reel 0565: put the music bed (audio/r0565_music_vN.wav) on its own "Music" audio track of "0565 Edit", in its own AppendToTimeline
call, and touch nothing else. Prints every track's clip count before and after. usage (repo root): python -X utf8 videos/0565/work/add_music.py 1"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
r, p, mp = connect("0565")
tl = timelines(p)["0565 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
count = lambda: {(k, tl.GetTrackName(k, i)): len(tl.GetItemListInTrack(k, i) or []) for k in ("video", "audio") for i in range(1, tl.GetTrackCount(k) + 1)}
before = count()
ti = next((i for i in range(1, tl.GetTrackCount("audio") + 1) if tl.GetTrackName("audio", i) == "Music"), None)
if ti is None:
    tl.AddTrack("audio", "stereo"); ti = tl.GetTrackCount("audio"); tl.SetTrackName("audio", ti, "Music")
old = tl.GetItemListInTrack("audio", ti) or []
if old: tl.DeleteClips(old, False)
item = media(mp, os.path.abspath(os.path.join(HERE, "..", "audio", f"r0565_music_v{sys.argv[1]}.wav")), bin_(mp, "0565 build"))
end = tl.GetEndFrame() - t0
n = end                                                   # a WAV reports no "Frames"; the bed is baked to the timeline length
mp.AppendToTimeline([{"mediaPoolItem": item, "startFrame": 0, "endFrame": n, "trackIndex": ti, "recordFrame": t0, "mediaType": 2}])
print("Music", [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack("audio", ti) or []], "timeline end", end)
after = count()
print("other tracks changed:", {k: (before.get(k), v) for k, v in after.items() if k[1] != "Music" and before.get(k) != v} or "none")
mp.SetCurrentFolder(mp.GetRootFolder()); print("saved", r.GetProjectManager().SaveProject())
