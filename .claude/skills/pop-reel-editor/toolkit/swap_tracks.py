"""Refill only some tracks of a reel's built timeline from reel.json, keeping everything else (the user's logo stretch,
their own cuts and punch-ins on the footage). Use after a re-render instead of build_reel.py.
python -X utf8 scripts/swap_tracks.py videos/<reel> "B-roll" "Pop-ups" "Face circle" [SFX] [Music] [--after videos/<reel>/work/punch_in.py]
Video track names come from reel.json (broll "track", default "B-roll"; overlays "track"). SFX refills every SFX cue from the
baked plan (bake into a NEW audio_dir first: WAVs Resolve has imported are locked); Music refills the bed too.
Overlays may list the same track twice (e.g. "Behind" = layer v1 with ranges + a patched piece at one range)."""
import os, subprocess, sys
from reel import Reel
from resolve_api import connect, bin_, media, Timeline

args = sys.argv[1:]
after = None
if "--after" in args:
    i = args.index("--after"); after = args[i + 1]; del args[i:i + 2]
reel = Reel(args[0])
want = set(args[1:])
r, p, mp = connect(reel["project"])
tl = Timeline(p, mp, reel["timeline"])
pool = {c.GetName(): c for c in mp.GetRootFolder().GetClipList()}
for b in reel.get("broll", []):
    if b.get("track", "B-roll") in want:
        item = pool[b["clip"]] if "clip" in b else media(mp, reel.path(b["file"]), bin_(mp, "Stock"))
        for x in tl.put(item, b.get("src", 0), b["frames"], tl.track("video", b.get("track", "B-roll")), b["record"]) or []:
            for k, v in b.get("transform", {}).items():
                x.SetProperty(k, v)
for o in reel.get("overlays", []):
    if o["track"] not in want:
        continue
    item = media(mp, reel.path(o["file"]), bin_(mp, o.get("bin", "Pop-ups")))
    ti = tl.track("video", o["track"])
    for a, b in o.get("ranges") or []:
        tl.put(item, a, b - a, ti, a)
    if not o.get("ranges"):
        src = o.get("src", 0)
        n = o.get("frames") or min(int(item.GetClipProperty("Frames")) - src, reel.total - o.get("record", 0))
        tl.put(item, src, n, ti, o.get("record", 0))
if "SFX" in want:      # same track packing as build_reel.py
    sfx_tracks, ends = [], []
    for c in reel.plan():
        if c.get("track"):
            if c["track"] in want:
                tl.put(media(mp, c["file"], bin_(mp, "Music")), 0, c["frames"], tl.track("audio", c["track"]), c["record"], 2)
            continue
        k = next((i for i, e in enumerate(ends) if c["record"] >= e), None)
        if k is None:
            k = len(ends); ends.append(0)
            sfx_tracks.append(tl.track("audio", "SFX" if k == 0 else f"SFX {k + 1}"))
        ends[k] = c["record"] + c["frames"]
        tl.put(media(mp, c["file"], bin_(mp, "SFX")), 0, c["frames"], sfx_tracks[k], c["record"], 2)
tl.dump()
if after:
    subprocess.run([sys.executable, "-X", "utf8", after], check=True)
