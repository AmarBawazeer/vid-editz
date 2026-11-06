"""Punch in on a hero line, after build_reel.py: zoom the footage piece and the cutout piece over it by the same amount so the
cutout stays locked to the footage. Split the footage at those frames in the source timeline first (items can't be trimmed via the API).
python -X utf8 scripts/punch_in.py videos/<reel> 1.15 Footage:595-717 Cutout:624-705
Track:a-b = the item on that track that starts at frame a and ends at frame b (frames from the timeline start)."""
import sys
from reel import Reel
from resolve_api import connect, timelines

reel = Reel(sys.argv[1])
zoom = float(sys.argv[2])
r, p, mp = connect(reel.get("project"))
tl = timelines(p)[reel["timeline"]]
p.SetCurrentTimeline(tl)
t0 = tl.GetStartFrame()
names = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
for spec in sys.argv[3:]:
    track, rng = spec.rsplit(":", 1)
    a, b = map(int, rng.split("-"))
    hit = [x for x in tl.GetItemListInTrack("video", names[track]) or [] if (x.GetStart() - t0, x.GetEnd() - t0) == (a, b)]
    for x in hit:
        print(track, a, b, "zoom", zoom, x.SetProperty("ZoomX", zoom) and x.SetProperty("ZoomY", zoom))
    if not hit:
        print("no item on", track, "at exactly", a, b)
