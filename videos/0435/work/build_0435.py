"""Reel 0435: build the editable timeline "0435 Edit" in the Resolve project 0435 (duplicate of the user's Timeline 1,
which stays untouched: their 15 pieces on V1 + their Adjustment Clip on V2 come along).
Tracks (bottom -> top): V1 footage (punch-ins on 3 pieces) · V2 Adjustment Clip (user grade) · Cut FX (zoom-throughs) ·
Behind (words) · Cutout (him, over the words) · B-roll A · B-roll B · Pop-ups · Face circle · Captions · Logo · Outro ·
Safe zone (off). Audio: A1 voice (user) · SFX transitions · SFX graphics. One clip per element/cue so each stays editable.
Run with system python (Resolve scripting):  python -X utf8 videos/0435/work/build_0435.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts")); sys.path.insert(0, HERE)
from resolve_api import connect, bin_, media, Timeline
import plan as P

r, p, mp = connect("0435")
R = os.path.abspath(P.REEL); RN = os.path.join(R, "renders")
mp.SetCurrentFolder(mp.GetRootFolder())
B = bin_(mp, "0435 build")
T = Timeline(p, mp, "0435 Edit", source="Timeline 1")
tl, t0 = T.tl, T.t0
G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))
ONLY = set(sys.argv[1:])            # e.g. "behind captions circle": rebuild just those sections (their tracks only)
want = lambda k: not ONLY or k in ONLY
import glob, re
def newest(stem):                    # renders/<stem>_vN.mov with the highest N (re-renders always get a new name)
    fs = sorted(glob.glob(os.path.join(RN, stem + "_v*.mov")), key=lambda f: int(re.search(r"_v(\d+)\.mov$", f).group(1)))
    return os.path.basename(fs[-1]) if fs else stem + "_v1.mov"
ready = lambda f: os.path.exists(os.path.join(RN, f)) or print("not rendered yet, skipped:", f)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))
ORDER = ["Cut FX", "Behind", "Cutout", "B-roll A", "B-roll B", "Pop-ups", "Face circle", "Captions", "Logo", "Outro", "Safe zone"]
if not ONLY:                         # full build: create every track now, in this order (bottom -> top)
    for n in ORDER:
        T.track("video", n)
M = lambda path: media(mp, os.path.abspath(path), B)

if want("base"):
  # --- V1 punch-ins (pieces of the user's cut, duplicated: Timeline 1 itself is not touched)
  for it in tl.GetItemListInTrack("video", 1):
      s = it.GetStart() - t0
      z = P.ZOOM.get(s, 1.0)
      it.SetProperty("ZoomX", z); it.SetProperty("ZoomY", z)
      if z != 1.0: print("punch-in", s, z)

  # --- zoom-through transitions (graded frames, above the adjustment clip)
  ti = T.track("video", "Cut FX")
  for cut in P.ZT:
      T.put(M(os.path.join(RN, "zc", f"zc_{cut:04d}_v1.mov")), 0, 11, ti, cut - 5)

if want("behind") and ready(newest("behind")):
    # --- behind words + the cutout over them (same zoom as the footage piece under it)
    tb = T.track("video", "Behind"); tc = T.track("video", "Cutout")
    beh, cut_mov = M(os.path.join(RN, newest("behind"))), M(os.path.join(RN, "cutout_v1.mov"))
    for a, b, z in P.CUTOUT:
        b = min(b, nframes(beh))
        T.put(beh, a, b - a, tb, a)
        T.put(cut_mov, a, b - a, tc, a)
        it = [x for x in tl.GetItemListInTrack("video", tc) if x.GetStart() - t0 == a][0]
        it.SetProperty("ZoomX", z); it.SetProperty("ZoomY", z)

if want("base"):
    # --- B-roll (A lower, B upper; dissolves are baked into the alpha)
    tA, tB = T.track("video", "B-roll A"), T.track("video", "B-roll B")
    for c in P.BROLL:
        T.put(M(c["file"]), 0, c["rout"] - c["rin"], tA if c["track"] == "BA" else tB, c["rin"])

if want("popups") and ready(newest("popups")):
    # --- pop-ups: one clip per pop-up, cut from the full-length render at quiet frames
    tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, newest("popups")))
    for a, b in [(0, 126), (126, 224), (552, 639), (776, 841), (842, 1069), (1166, 1238), (1330, 1442)]:
        b = min(b, int(pop.GetClipProperty("Frames") or b))      # a render can stop at its last tween
        T.put(pop, a, b - a, tp, a)

if want("circle") and ready(newest("circle")):
    # --- face circle over the opaque B-roll stretches
    tf = T.track("video", "Face circle"); circ = M(os.path.join(RN, newest("circle")))
    for a, b in P.CIRCLES:
        T.put(circ, a - 1, b - a + 2, tf, a - 1)

if want("captions") and ready(newest("captions")):
    # --- captions: one clip per cue (2-3 words)
    tcap = T.track("video", "Captions"); cap = M(os.path.join(RN, newest("captions")))
    for a, b, txt in G["cues"]:
        fa, fb = round(a * 30), round(b * 30)
        fb = min(fb, nframes(cap))
        T.put(cap, fa, fb - fa, tcap, fa)

if want("base"):
    # --- logo (Felix Only Logo + soft shadow, user's 0424 look) and the outro (alpha fade-in, opaque at 1442)
    T.put(M(os.path.join(RN, "logo_only_shadow_1442f.mov")), 0, P.END, T.track("video", "Logo"), 0)
    T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, 167, T.track("video", "Outro"), P.OUTRO_AT)

    # --- safe-zone guide, switched off
    ts = T.track("video", "Safe zone")
    T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
    tl.SetTrackEnable("video", ts, False)

if want("base"):
    # --- SFX beds (each in its own call; never linked to the voice)
    for name, f in [("SFX transitions", "r0435_sfx_transitions_v2.wav"), ("SFX graphics", "r0435_sfx_graphics_v2.wav")]:
        ta = T.track("audio", name)
        item = M(os.path.join(R, "audio", f))
        n = int(float(item.GetClipProperty("Frames") or 0)) or 1597
        T.put(item, 0, min(n, 1597), ta, 0, mtype=2)

T.dump()
