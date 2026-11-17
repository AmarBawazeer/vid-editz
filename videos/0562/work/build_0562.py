"""Reel 0562 "thakna mana hai": build the editable timeline "0562 Edit" in the Resolve project 0562.
Timeline 1 (the zero-pause base cut from build_cut.py, 16 pieces) stays untouched.
"0562 Edit" starts life as an imported .drt that holds ONE blank Adjustment Clip of the reel's length
(scripts/adjustment_clip_drt.py: the API cannot create one), so the user gets a real, editable grade clip. The look
(a light CDL, see LOOK) sits ONLY on that Adjustment Clip: no source clip, Camera clip or B-roll is colour-corrected.
Tracks (bottom -> top): Footage (plain pieces + voice) · Cut FX (the close stretches: push in through one cut, hold, pull out through the
next; never in-and-out on one shot; make_zoomcut.py) · B-roll A · Face circle (his live face while a B-roll covers the frame) · Behind text (3D hook words) ·
Cutout (the presenter cut out of the Camera clip, so the word sits behind him) · GRADE (Adjustment Clip) · Film grain (Overlay) · Pop-ups · Logo · Outro · Safe zone (off).
Audio: A1 voice (cleaned, -14 LUFS, inside the footage clip) · SFX transitions · SFX graphics. No music, no captions track.
Run with system python from the repo root: python -X utf8 videos/0562/work/build_0562.py"""
import json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines, Timeline
import adjustment_clip_drt as ADJ

r, p, mp = connect("0562")
RN = os.path.join(REEL, "renders")
POP, BEHIND, CUTV, SFXV, CIRV, BDV = "popups_v2.mov", "behind_v1.mov", 2, 1, 1, 1
PLAN = json.load(open(os.path.join(HERE, "plan.json"))); PIECES = PLAN["pieces"]
END, OUTRO_AT, OUTRO_N = PLAN["end"], 1362, 167
NAME = "0562 Edit"
UNDER = ["Footage", "Cut FX", "B-roll A", "Face circle", "Backdrop", "Behind text", "Cutout"]      # footage-type layers, under the grade
GRADE = "GRADE (Adjustment Clip: edit me)"
LOOK = {"NodeIndex": "1", "Slope": "1.02 1.0 0.985", "Offset": "-0.020 -0.019 -0.015", "Power": "1.06 1.06 1.06", "Saturation": "1.05"}

mp.SetCurrentFolder(mp.GetRootFolder())
NEW = NAME not in timelines(p)
if NEW:
    drt = ADJ.make(END, os.path.join(tempfile.gettempdir(), NAME + ".drt"))
    tl = mp.ImportTimelineFromFile(drt, {"importSourceClips": False})
    tl.SetName(NAME); p.SetCurrentTimeline(tl)
    for _ in UNDER:
        tl.AddTrack("video", {"index": 1})             # inserts below: the Adjustment Clip moves up
    for i, n in enumerate(UNDER):
        tl.SetTrackName("video", i + 1, n)
    tl.SetTrackName("video", len(UNDER) + 1, GRADE)
    tl.SetTrackName("audio", 1, "Voice")
B = bin_(mp, "0562 build")
T = Timeline(p, mp, NAME)
tl, t0 = T.tl, T.t0
M = lambda path, b=B: media(mp, os.path.abspath(path), b)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))

# --- Footage + voice (V1 + A1 together, one clip per kept piece), then the Camera clips over them
tf = T.track("video", "Footage"); T.track("audio", "Voice")
src = M(os.path.join(HERE, "IMG_0562_cfr30_v1.mov"), bin_(mp, "0562 footage"))
for q in PIECES:
    mp.AppendToTimeline([{"mediaPoolItem": src, "startFrame": q["src_in"], "endFrame": q["src_out"], "trackIndex": tf, "recordFrame": t0 + q["rec"]}])
sys.path.insert(0, HERE)
import make_zoomcut as MZ
ti = T.track("video", "Cut FX")
for a, b, vis in MZ.CLOSE:        # one clip per close stretch: push in through its first cut, hold, pull out through its last
    T.put(M(os.path.join(RN, "zoom", f"punch_{a}_v{MZ.VER}.mov")), 0, b + (MZ.POST if vis else 0) - (a - MZ.PRE), ti, a - MZ.PRE)

sys.path.insert(0, HERE)
import make_broll as MB
tba, tfc = T.track("video", "B-roll A"), T.track("video", "Face circle")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, c[4] - c[3], tba, c[3])
    T.put(M(os.path.join(RN, f"circle_{c[0]}_v{CIRV}.mov")), 0, c[4] - c[3] - 6, tfc, c[3] + 3)

G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))["behind"]
if "Backdrop" not in [tl.GetTrackName("video", i) for i in range(1, tl.GetTrackCount("video") + 1)]:     # soft, dim wall under the behind-words
    k = next(i for i in range(1, tl.GetTrackCount("video") + 1) if tl.GetTrackName("video", i) == "Behind text")
    tl.AddTrack("video", {"index": k}); tl.SetTrackName("video", k, "Backdrop")
tbd, tb, tc = T.track("video", "Backdrop"), T.track("video", "Behind text"), T.track("video", "Cutout")
beh = M(os.path.join(RN, BEHIND))
for key, (a, b) in G.items():
    T.put(beh, a, b - a, tb, a)
    T.put(M(os.path.join(RN, f"backdrop_{key}_v{BDV}.mov")), 0, b - a, tbd, a)
    T.put(M(os.path.join(RN, f"cutout_{key}_v{CUTV}.mov")), 0, b - a, tc, a)

# --- the grade: ONLY on the Adjustment Clip
names = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
adj = tl.GetItemListInTrack("video", names[GRADE]) or []
print("adjustment clip:", [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in adj], "CDL set:", [x.SetCDL(LOOK) for x in adj] if NEW else "kept (the timeline existed: the user may have regraded)")

tg = T.track("video", "Film grain"); grain = M(os.path.join(RN, "cine_grain_120f_v1.mov"))
for a in range(0, END, 120):
    T.put(grain, 0, min(120, END - a), tg, a)
for it in tl.GetItemListInTrack("video", tg):
    it.SetProperty("CompositeMode", 6); it.SetProperty("Opacity", 55.0)        # 6 = Overlay: mid-grey is neutral

tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, POP))
SPLIT = [0, 66, 163, 292, 408, 496, 598, 686, 848, 942, 1028, 1090, 1164, 1212, 1290, END]      # quiet frames between pop-ups
for a, b in zip(SPLIT, SPLIT[1:]):
    T.put(pop, a, min(b, nframes(pop)) - a, tp, a)
T.put(M(os.path.join(RN, "logo_only_shadow_1384f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, OUTRO_N, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", f"r0562_sfx_transitions_v{SFXV}.wav"), ("SFX graphics", f"r0562_sfx_graphics_v{SFXV}.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + OUTRO_N), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
r.GetProjectManager().SaveProject()
