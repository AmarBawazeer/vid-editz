"""Build a reel's Resolve timeline from videos/<reel>/reel.json (Resolve open on the right project).
Duplicates "source_timeline" (left untouched) as "timeline" the first time, then (re)fills, found by NAME:
  video: B-roll (+ "B-roll behind") · each overlay track in reel.json order (kit: Behind · Cutout · Pop-ups · Face circle) · Logo (the PNG: the user stretches it) · End card ·
         overlays marked "top" (e.g. Phone number) · Safe zone (disabled)
  audio: Music · SFX / SFX 2 / SFX 3 from <audio_dir>/plan.json (bake it first with sfx_bake.py)
Re-running clears and refills only those tracks, so it is safe after a re-render (render to a NEW name: Resolve
locks imported files). Plain Python 3.12 only: python -X utf8 scripts/build_reel.py videos/<reel>"""
import sys
from reel import Reel, LOGO_RESOLVE, SAFE_ZONE
from resolve_api import connect, bin_, media, Timeline

reel = Reel(sys.argv[1] if len(sys.argv) > 1 else ".")
r, p, mp = connect(reel.get("project"))
tl = Timeline(p, mp, reel["timeline"], reel.get("source_timeline"))

pool = {c.GetName(): c for c in mp.GetRootFolder().GetClipList()}
for b in reel.get("broll", []):
    # "clip" = a clip the user dropped in the media pool root (by name); "transform" = punch-in ({"ZoomX": 2, "ZoomY": 2, "Pan": ...})
    item = pool[b["clip"]] if "clip" in b else media(mp, reel.path(b["file"]), bin_(mp, "Stock"))
    for x in tl.put(item, b.get("src", 0), b["frames"], tl.track("video", b.get("track", "B-roll")), b["record"]) or []:
        for k, v in b.get("transform", {}).items():
            x.SetProperty(k, v)


def overlays(top):
    for o in reel.get("overlays", []):
        if bool(o.get("top")) != top:
            continue
        item = media(mp, reel.path(o["file"]), bin_(mp, o.get("bin", "Pop-ups")))
        ti = tl.track("video", o["track"])
        if o.get("ranges"):            # timeline-aligned layer (e.g. the cutout) used only in these [start, end) frame ranges
            for a, b in o["ranges"]:
                tl.put(item, a, b - a, ti, a)
            continue
        src = o.get("src", 0)
        n = o.get("frames") or min(int(item.GetClipProperty("Frames")) - src, reel.total - o.get("record", 0))
        tl.put(item, src, n, ti, o.get("record", 0))


overlays(False)
if reel.logo():
    for x in tl.put(media(mp, reel.logo(), bin_(mp, "Brand")), 0, 150, tl.track("video", "Logo"), 0) or []:
        for k, v in LOGO_RESOLVE.items():
            x.SetProperty(k, v)
    print(f"Logo PNG placed at 150 frames: stretch it to frame {reel.end} on the timeline")
if reel.outro:
    o = reel.outro
    tl.put(media(mp, reel.outro_file()[0], bin_(mp, "Brand")), o.get("src", 2), o["frames"], tl.track("video", "End card"), reel.end)
overlays(True)
if reel.get("safe_zone", True):
    ts = tl.track("video", "Safe zone")
    tl.put(media(mp, SAFE_ZONE, bin_(mp, "Brand")), 0, 150, ts, 0)
    tl.tl.SetTrackEnable("video", ts, False)

sfx_tracks, ends = [], []
for c in reel.plan():
    if c.get("track"):
        tl.put(media(mp, c["file"], bin_(mp, "Music" if c["track"] == "Music" else "SFX")), 0, c["frames"], tl.track("audio", c["track"]), c["record"], 2)
        continue
    k = next((i for i, e in enumerate(ends) if c["record"] >= e), None)     # first SFX track free at this cue
    if k is None:
        k = len(ends); ends.append(0)
        sfx_tracks.append(tl.track("audio", "SFX" if k == 0 else f"SFX {k + 1}"))
    ends[k] = c["record"] + c["frames"]
    tl.put(media(mp, c["file"], bin_(mp, "SFX")), 0, c["frames"], sfx_tracks[k], c["record"], 2)

tl.dump()
