"""Export stills of the current Resolve timeline (graded, all tracks) at frame offsets from its start:
python -X utf8 scripts/resolve_still.py <out_dir> 49 120 ...  -> <out_dir>/rs_0049.png ...
ExportCurrentFrameAsStill lags one seek behind on EVERY call, so each frame is exported twice. Leaves the render format
alone (unlike frame captures from the Deliver page)."""
import os, sys
from resolve_api import connect

r, p, _ = connect()
tl = p.GetCurrentTimeline()
out_dir, frames = sys.argv[1], [int(f) for f in sys.argv[2:]]
os.makedirs(out_dir, exist_ok=True)
fps = round(float(p.GetSetting("timelineFrameRate")))
t0 = tl.GetStartFrame()
print(tl.GetName())
page = r.GetCurrentPage(); r.OpenPage("color")
junk = os.path.abspath(os.path.join(out_dir, "_lag.png"))
for f in frames:
    n = t0 + f
    tc = f"{n // fps // 3600:02d}:{n // fps // 60 % 60:02d}:{n // fps % 60:02d}:{n % fps:02d}"
    out = os.path.abspath(os.path.join(out_dir, f"rs_{f:04d}.png"))
    # every export shows the frame of the PREVIOUS seek: seek, throw one export away, seek again, export
    tl.SetCurrentTimecode(tc); p.ExportCurrentFrameAsStill(junk)
    tl.SetCurrentTimecode(tc); print(f, p.ExportCurrentFrameAsStill(out), out)
if os.path.exists(junk):
    os.remove(junk)
r.OpenPage(page)
