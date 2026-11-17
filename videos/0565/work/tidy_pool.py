"""Reel 0565: remove superseded clips (usage 0) from the "0565 build" bin, reset the render format, save."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_
r, p, mp = connect("0565")
b = bin_(mp, "0565 build")
old = [c for c in b.GetClipList() or [] if str(c.GetClipProperty("Usage")) == "0" and not c.GetName().startswith("reels_safe_zone")]   # the guide sits on a disabled track (usage 0)
print("removing", [c.GetName() for c in old]); old and mp.DeleteClips(old)
p.SetCurrentRenderFormatAndCodec("mp4", "H264"); mp.SetCurrentFolder(mp.GetRootFolder())
print("saved", r.GetProjectManager().SaveProject())
