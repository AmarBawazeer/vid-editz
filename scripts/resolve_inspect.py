"""Print the current project's colour settings and every track/clip of the current timeline (offsets from its start),
with the footage clips' transform, fps and input colour space. python -X utf8 scripts/resolve_inspect.py
Expected colour (references/resolve-gotchas.md): rcmInputDRT "Saturation Preserving", output DRT DaVinci, working luminance Custom 100."""
from resolve_api import connect

r, p, _ = connect()
tl = p.GetCurrentTimeline()
print("project", p.GetName(), "| timeline", tl.GetName(), "| fps", p.GetSetting("timelineFrameRate"),
      p.GetSetting("timelineResolutionWidth"), "x", p.GetSetting("timelineResolutionHeight"))
for k in ("colorScienceMode", "colorSpaceTimeline", "colorSpaceOutput", "rcmInputDRT", "rcmOutputDRT",
          "timelineWorkingLuminanceMode", "timelineWorkingLuminance"):
    print(" ", k, repr(p.GetSetting(k)))
t0 = tl.GetStartFrame()
for kind in ("video", "audio", "subtitle"):
    for i in range(1, tl.GetTrackCount(kind) + 1):
        items = tl.GetItemListInTrack(kind, i) or []
        print(f"{kind} {i} \"{tl.GetTrackName(kind, i)}\" enabled={tl.GetIsTrackEnabled(kind, i)} {len(items)} clips")
        for x in items[:40]:
            mpi = x.GetMediaPoolItem()
            extra = ""
            if kind == "video" and mpi:
                extra = " %s fps %s | %s" % (mpi.GetClipProperty("FPS"), mpi.GetClipProperty("Input Color Space"),
                                             {k: x.GetProperty(k) for k in ("ZoomX", "Pan", "Tilt")})
            print(f"    {x.GetName()[:40]:40s} {x.GetStart() - t0:6d}-{x.GetEnd() - t0:6d} src {x.GetLeftOffset()}{extra}")
