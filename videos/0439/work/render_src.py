"""Reel 0439: render the user's Timeline 1 (a) graded with audio -> work/graded.mov, (b) raw V1 only -> work/raw_v1.mov
(from a temporary duplicate with the Adjustment Clip deleted; SetTrackEnable is unreliable for renders)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, timelines
r, p, mp = connect("chabutramission")

def render(tl, name, audio):
    p.SetCurrentTimeline(tl)
    p.SetCurrentRenderFormatAndCodec("mov", "ProRes422HQ")
    p.SetRenderSettings({"SelectAllFrames": True, "TargetDir": HERE, "CustomName": name, "ExportVideo": True,
                         "ExportAudio": audio, "FormatWidth": 1080, "FormatHeight": 1920})
    if audio:
        p.SetRenderSettings({"AudioCodec": "lpcm", "AudioBitDepth": 24, "AudioSampleRate": 48000})
    job = p.AddRenderJob(); p.StartRendering(job)
    while p.IsRenderingInProgress(): time.sleep(2)
    print(name, p.GetRenderJobStatus(job)); p.DeleteRenderJob(job)

tls = timelines(p); src = tls["Timeline 1"]
which = sys.argv[1:] or ["graded", "raw"]
if "graded" in which:
    render(src, "graded", True)
if "raw" in which:
    p.SetCurrentTimeline(src)
    dup = src.DuplicateTimeline("tmp raw v1")
    p.SetCurrentTimeline(dup)
    for i in range(2, dup.GetTrackCount("video") + 1):
        items = dup.GetItemListInTrack("video", i) or []
        if items: dup.DeleteClips(items, False)
    render(dup, "raw_v1", False)
    p.SetCurrentTimeline(src)
    mp.DeleteTimelines([dup])
p.SetCurrentRenderFormatAndCodec("mp4", "H264")
