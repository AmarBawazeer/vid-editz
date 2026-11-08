"""Reel 0435, after the user's regrade (2026-11-07): put every footage-type layer UNDER the user's Adjustment Clip so their
grade colours it exactly like the main shot (now and after any later tweak), rebuilt from the raw V1 render.
In place on "0435 Edit" (keeps the user's adjustment clip, their Smooth Cut on V1 and their clip nudges):
  V1 footage · Cut FX · Behind · Cutout · B-roll A · B-roll B · Face circle · [Adjustment Clip] · Pop-ups · Captions · Logo · Outro
Positions and in-points are read from the current timeline items, so user trims/moves survive."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RN = os.path.join(os.path.dirname(HERE), "renders")
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, timelines, bin_, media

r, p, mp = connect("0435")
tl = timelines(p)["0435 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
mp.SetCurrentFolder(mp.GetRootFolder()); B = bin_(mp, "0435 build")
M = lambda f: media(mp, os.path.join(RN, f), B)


def names():
    return {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}


def items(name):
    return sorted(tl.GetItemListInTrack("video", names()[name]) or [], key=lambda x: x.GetStart())


def put(item, src, n, ti, rec):
    got = mp.AppendToTimeline([{"mediaPoolItem": item, "startFrame": src, "endFrame": src + n, "trackIndex": ti, "recordFrame": t0 + rec, "mediaType": 1}])
    if not got: print("  APPEND FAILED", item.GetName(), src, n, rec)
    return got[0] if got else None


adj_i = next(i for i in range(1, tl.GetTrackCount("video") + 1) if any("Adjustment" in x.GetName() for x in tl.GetItemListInTrack("video", i) or []))
print("adjustment clip on V%d" % adj_i)
# capture what is there now (record start, record end, source in, zoom, media name)
LAYERS = ["Cut FX", "Behind", "Cutout", "B-roll A", "B-roll B", "Face circle"]
old = {n: [(x.GetStart() - t0, x.GetEnd() - t0, x.GetLeftOffset(), x.GetProperty("ZoomX") or 1.0, x.GetName(), x.GetMediaPoolItem()) for x in items(n)] for n in LAYERS}
for n in LAYERS: print(n, [(a, b, s, z, nm) for a, b, s, z, nm, _ in old[n]])

# 1) six new tracks directly under the adjustment clip (insert at its index; last inserted ends lowest)
for n in reversed(LAYERS):
    ok = tl.AddTrack("video", {"index": adj_i})
    tl.SetTrackName("video", adj_i, n + " *")
    if not ok: sys.exit("AddTrack with index failed")
print("tracks now:", list(names()))

# 2) refill: new raw-based renders where the old ones were baked from the old grade, same media otherwise
NEW = {"zc_0484_v1.mov": "zc/zc_0484_v2.mov", "zc_1075_v1.mov": "zc/zc_1075_v2.mov", "zc_1256_v1.mov": "zc/zc_1256_v2.mov",
       "behind_v1.mov": "behind_v2.mov", "circle_v2.mov": "circle_v3.mov"}
for n in LAYERS:
    ti = names()[n + " *"]
    for a, b, s, z, nm, mpi in old[n]:
        if n == "Cutout":                                  # two short raw cutouts: live = raw frames 430.., spend = 1258..
            f, base = ("cutout_live_v2.mov", 430) if a < 900 else ("cutout_spend_v2.mov", 1258)
            it = put(M(f), a - base, b - a, ti, a)
        elif nm in NEW:
            it = put(M(NEW[nm]), s, b - a, ti, a)
        else:
            it = put(mpi, s, b - a, ti, a)
        if it and z != 1.0:
            it.SetProperty("ZoomX", z); it.SetProperty("ZoomY", z)

# 3) delete the old tracks above the adjustment clip (highest index first)
for n in sorted(LAYERS, key=lambda n: -names()[n]):
    i = names()[n]
    its = tl.GetItemListInTrack("video", i) or []
    if its: tl.DeleteClips(its, False)
    print("delete track", n, i, tl.DeleteTrack("video", i))
for n in LAYERS:
    tl.SetTrackName("video", names()[n + " *"], n)

# 4) restyled pop-ups (popups_v3), same record ranges and in-points as now
pi = names()["Pop-ups"]; cur = [(x.GetStart() - t0, x.GetEnd() - t0, x.GetLeftOffset()) for x in items("Pop-ups")]
tl.DeleteClips(items("Pop-ups"), False)
pop = M("popups_v3.mov")
for a, b, s in cur:
    put(pop, s, b - a, pi, a)

for i in range(1, tl.GetTrackCount("video") + 1):
    print(i, tl.GetTrackName("video", i), [(x.GetName()[:24], x.GetStart() - t0, x.GetEnd() - t0) for x in tl.GetItemListInTrack("video", i) or []][:8])
for i in range(1, tl.GetTrackCount("audio") + 1):
    print("A%d" % i, tl.GetTrackName("audio", i), len(tl.GetItemListInTrack("audio", i) or []))
