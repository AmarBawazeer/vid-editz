"""Render the GRADED footage of a Resolve timeline (footage track + the user's Adjustment Clip only, every other video
track switched off for the render and switched back after) to <out_dir>/graded.mov (ProRes 422 HQ, no audio) and an
H.264 copy <kit_dir>/assets/footage.mp4 for the face circle. The cutout is made from graded.mov, so on the timeline
it sits ABOVE the adjustment clip and matches the footage under it exactly.
python -X utf8 scripts/resolve_graded.py <out_dir> [kit_dir] [timeline]     (Resolve open on the project)
Then: npx hyperframes remove-background <out_dir>/graded.mov -o renders/cutout_v1.mov"""
import os, subprocess, sys, time
from resolve_api import connect, timelines

r, p, _ = connect()
out_dir = os.path.abspath(sys.argv[1])
kit = sys.argv[2] if len(sys.argv) > 2 else None
tl = timelines(p)[sys.argv[3]] if len(sys.argv) > 3 else p.GetCurrentTimeline()
p.SetCurrentTimeline(tl)
os.makedirs(out_dir, exist_ok=True)

n = tl.GetTrackCount("video")
footage = next(i for i in range(1, n + 1) if tl.GetItemListInTrack("video", i))
adjust = {i for i in range(1, n + 1) for x in (tl.GetItemListInTrack("video", i) or []) if "adjustment" in x.GetName().lower()}
keep = {footage} | adjust
was = {i: tl.GetIsTrackEnabled("video", i) for i in range(1, n + 1)}
print("rendering tracks", sorted(keep), [tl.GetTrackName("video", i) for i in sorted(keep)])
try:
    for i in range(1, n + 1):
        tl.SetTrackEnable("video", i, i in keep)
    p.SetCurrentRenderFormatAndCodec("mov", "ProRes422HQ")
    p.SetRenderSettings({"SelectAllFrames": True, "TargetDir": out_dir, "CustomName": "graded", "ExportVideo": True,
                         "ExportAudio": False, "FormatWidth": 1080, "FormatHeight": 1920})
    job = p.AddRenderJob()
    p.StartRendering(job)
    while p.IsRenderingInProgress():
        time.sleep(2)
    print("render", p.GetRenderJobStatus(job))
    p.DeleteRenderJob(job)
finally:
    p.SetCurrentTimeline(tl)                             # SetTrackEnable silently fails on a timeline that isn't current
    for i, e in was.items():
        tl.SetTrackEnable("video", i, e)
    p.SetCurrentRenderFormatAndCodec("mp4", "H264")      # leave Deliver on the usual reel format
graded = os.path.join(out_dir, "graded.mov")
if kit:
    os.makedirs(os.path.join(kit, "assets"), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", graded, "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-g", "15", "-an", os.path.join(kit, "assets", "footage.mp4")], check=True)
print("wrote", graded)
