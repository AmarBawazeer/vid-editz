"""Reel 0569 polish after the user's own fix of "0569 Edit" (2026-11-16). Swaps ONLY:
  B-roll A: b1 (now 84-190, covers the user's new cut 99 from inside its opaque hold), b3 (558-672, the user's position + 2 f so cut 657 is covered),
            b5 (one clip 968-1076 with a fade-out, replacing the user's freeze-frame extension).
  Face circle: b1 (re-made from the user's cut: the old disc showed the deleted "Doctors ka kaam" piece) and b5 (968-1076 with a proper exit).
  Magazine text -> ed_text_v5 (same spots), Captions -> ed_caps_v3 (the user's two moved Parents clips keep their spots; the rest follow CAPS),
  SFX beds -> v2. Everything else (footage, the user's cross dissolve, grade, logo, outro) is untouched.
usage (repo root): python -X utf8 videos/0569/work/polish_v3.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE); RN = os.path.join(REEL, "renders")
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines
r, p, mp = connect("0569")
tl = timelines(p)["0569 Edit"]; p.SetCurrentTimeline(tl); t0 = tl.GetStartFrame()
B = bin_(mp, "0569 build"); M = lambda path: media(mp, os.path.abspath(path), B)
V = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
A = {tl.GetTrackName("audio", i): i for i in range(1, tl.GetTrackCount("audio") + 1)}
items = lambda kind, ti: tl.GetItemListInTrack(kind, ti) or []
count = lambda: {(k, tl.GetTrackName(k, i)): len(items(k, i)) for k in ("video", "audio") for i in range(1, tl.GetTrackCount(k) + 1)}
before = count()


def put(item, off, n, ti, rec, mtype=None):
    d = {"mediaPoolItem": item, "startFrame": off, "endFrame": off + n, "trackIndex": ti, "recordFrame": t0 + rec}
    if mtype: d["mediaType"] = mtype
    return mp.AppendToTimeline([d])


def drop(kind, ti, pred):
    old = [x for x in items(kind, ti) if pred(x)]
    if old: tl.DeleteClips(old, False)
    return len(old)


# --- B-roll A
ba = V["B-roll A"]
print("B-roll removed", drop("video", ba, lambda x: x.GetName().split("_v")[0] in ("b1_doctor", "b3_news", "b5_plots")))
for name, rec, n in [("b1_doctor", 84, 106), ("b3_news", 558, 114), ("b5_plots", 968, 108)]:
    put(M(os.path.join(REEL, "broll", f"{name}_v3.mov")), 0, n, ba, rec)
# --- Face circle
fc = V["Face circle"]
print("circles removed", drop("video", fc, lambda x: x.GetName().startswith(("circle_b1_doctor", "circle_b5b6"))))
put(M(os.path.join(RN, "circle_b1_doctor_v3.mov")), 0, 100, fc, 87)
put(M(os.path.join(RN, "circle_b5_plots_v3.mov")), 0, 102, fc, 971)
# --- Magazine text: same spots, new render
mt = V["Magazine text"]
spots = [(x.GetStart() - t0, x.GetEnd() - x.GetStart(), x.GetLeftOffset()) for x in items("video", mt)]
drop("video", mt, lambda x: True); txt = M(os.path.join(RN, "ed_text_v5.mov"))
for rec, n, off in spots: put(txt, off, n, mt, rec)
# --- Captions: keep the user-moved clips' spots, re-place the rest from the cue list
cp = V["Captions"]
moved = [(x.GetStart() - t0, x.GetEnd() - x.GetStart(), x.GetLeftOffset()) for x in items("video", cp) if x.GetStart() - t0 != x.GetLeftOffset()]
drop("video", cp, lambda x: True); cap = M(os.path.join(RN, "ed_caps_v3.mov"))
for rec, n, off in moved: put(cap, off, n, cp, rec)
G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))
for a, b in G["caps"]:
    if any(off <= a < off + n for _, n, off in moved): continue
    put(cap, a, b - a, cp, a)
# --- SFX beds (audio only, one call each; re-check counts below)
for name, f in [("SFX transitions", "r0569_sfx_transitions_v2.wav"), ("SFX graphics", "r0569_sfx_graphics_v2.wav")]:
    ti = A[name]; drop("audio", ti, lambda x: True)
    it = M(os.path.join(REEL, "audio", f)); put(it, 0, int(float(it.GetClipProperty("Frames"))), ti, 0, 2)

after = count()
print("track counts changed:", {k: (before[k], after[k]) for k in before if before[k] != after[k]})
for name in ("B-roll A", "Face circle", "Magazine text", "Captions"):
    print(name, [(x.GetName()[:22], x.GetStart() - t0, x.GetEnd() - t0, x.GetLeftOffset()) for x in items("video", V[name])])
print("Footage", len(items("video", 1)), "Voice", len(items("audio", 1)))
mp.SetCurrentFolder(mp.GetRootFolder()); print("saved", r.GetProjectManager().SaveProject())
