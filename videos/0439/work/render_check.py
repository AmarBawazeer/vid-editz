"""Render 0439 Edit from Resolve to work/resolve_check.mp4 (QA only)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, timelines
r, p, mp = connect("chabutramission")
tl = timelines(p)["0439 Edit"]; p.SetCurrentTimeline(tl)
p.SetCurrentRenderFormatAndCodec("mp4", "H264")
p.SetRenderSettings({"SelectAllFrames": True, "TargetDir": HERE, "CustomName": "resolve_check", "ExportVideo": True, "ExportAudio": True,
                     "FormatWidth": 1080, "FormatHeight": 1920})
job = p.AddRenderJob(); p.StartRendering(job)
while p.IsRenderingInProgress(): time.sleep(2)
print(p.GetRenderJobStatus(job)); p.DeleteRenderJob(job)
