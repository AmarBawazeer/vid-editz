"""Reel 0565: relink the footage clip from the 4K ProRes work copy (v1, 3 GB) to the 1080x1920 H.264 copy (v2) so the 3 GB file can go
(the C: drive was full, 2026-11-15). Same frames, same fps, same audio; Timeline 1's 21 pieces keep their in/out points.
usage (repo root): python -X utf8 videos/0565/work/swap_source.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, timelines
r, p, mp = connect("0565")
b = bin_(mp, "0565 footage")
it = next(c for c in b.GetClipList() if "IMG_0565_cfr30" in c.GetName())
print("before", it.GetName(), it.GetClipProperty("Resolution"), it.GetClipProperty("Frames"))
print("replace", it.ReplaceClip(os.path.join(HERE, "IMG_0565_cfr30_v2.mov")))
print("after", it.GetName(), it.GetClipProperty("File Path"), it.GetClipProperty("Resolution"), it.GetClipProperty("Frames"))
tl = timelines(p)["Timeline 1"]; t0 = tl.GetStartFrame()
print("V1", [(x.GetStart() - t0, x.GetEnd() - t0, x.GetLeftOffset()) for x in tl.GetItemListInTrack("video", 1)][:4], len(tl.GetItemListInTrack("video", 1)))
print("saved", r.GetProjectManager().SaveProject())
