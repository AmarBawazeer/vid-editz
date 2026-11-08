"""Reel 0439: build the editable timeline "0439 Edit" in the Resolve project chabutramission (duplicate of the user's
Timeline 1, which stays untouched: their 7 pieces on V1 + their Adjustment Clip come along).
Tracks (bottom -> top): V1 footage (punch-in 1.15 on the last piece) · Cut FX (zoom-throughs, from the RAW V1 render) ·
B-roll (Chabutra footage, faces blurred) · Adjustment Clip (user grade, over everything that shows footage) · Pop-ups ·
Captions · Logo · Outro · Safe zone (off). Audio: A1 voice (user) · SFX transitions · SFX graphics.
One clip per element/cue so each stays editable. Run with system python:  python -X utf8 videos/0439/work/build_0439.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, Timeline

r, p, mp = connect("chabutramission")
RN = os.path.join(REEL, "renders")
mp.SetCurrentFolder(mp.GetRootFolder())
B = bin_(mp, "0439 build")
T = Timeline(p, mp, "0439 Edit", source="Timeline 1")
tl, t0 = T.tl, T.t0
M = lambda path: media(mp, os.path.abspath(path), B)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))
END, OUTRO_AT = 803, 791

# --- footage-type tracks go UNDER the user's Adjustment Clip (V2 in Timeline 1): insert at index 2 twice
names = [tl.GetTrackName("video", i) for i in range(1, tl.GetTrackCount("video") + 1)]
if "Cut FX" not in names:
    tl.AddTrack("video", {"index": 2}); tl.SetTrackName("video", 2, "B-roll")
    tl.AddTrack("video", {"index": 2}); tl.SetTrackName("video", 2, "Cut FX")
    adj = 4
    tl.SetTrackName("video", adj, "Grade (Adjustment Clip)")

# --- V1 punch-in on the closing line (piece starting at 745)
for it in tl.GetItemListInTrack("video", 1):
    if it.GetStart() - t0 == 745:
        it.SetProperty("ZoomX", 1.15); it.SetProperty("ZoomY", 1.15)
        print("punch-in 745 1.15")

ti = T.track("video", "Cut FX")
for cut in (311, 491):
    T.put(M(os.path.join(RN, "zc", f"zc_{cut:04d}_v2.mov")), 0, 11, ti, cut - 5)

sys.path.insert(0, HERE)
import make_broll as MB
tb = T.track("video", "B-roll")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, MB.rout(c) - c[2], tb, c[2])

# --- graphics above the grade
G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))
tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, "popups_v3.mov"))
for a, b in [(0, 70), (70, 182), (182, 310), (370, 472), (497, 627), (627, 745), (745, END)]:   # cut at quiet frames
    T.put(pop, a, min(b, nframes(pop)) - a, tp, a)
tc = T.track("video", "Captions"); cap = M(os.path.join(RN, "captions_v1.mov"))
for a, b, txt in G["cues"]:
    fa, fb = round(a * 30), round(b * 30)
    T.put(cap, fa, fb - fa, tc, fa)
T.put(M(os.path.join(RN, "logo_only_shadow_803f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, 167, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", "r0439_sfx_transitions_v4.wav"), ("SFX graphics", "r0439_sfx_graphics_v4.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + 167), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
