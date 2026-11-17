"""Reel 0565 "hero product, hero employee": build the editable timeline "0565 Edit" in the Resolve project 0565.
Timeline 1 (the zero-pause base cut from build_cut.py, 21 pieces) stays untouched.
"0565 Edit" starts life as an imported .drt that holds ONE blank Adjustment Clip of the reel's length (scripts/adjustment_clip_drt.py),
so the user gets a real, editable grade clip. The look (a light CDL, see LOOK) sits ONLY on that Adjustment Clip.
Tracks (bottom -> top): Footage (plain pieces + voice) · Cut FX (close stretches: push in through one cut, hold, pull out through the next) ·
B-roll A · B-roll B (a clip that dissolves over the one before) · Face circle · Backdrop (soft, dim picture under the magazine text) ·
Magazine text (the editorial pop-ups, one clip per pop-up) · Cutout (the presenter, so the words pass behind him) ·
GRADE (Adjustment Clip) · Film grain (Overlay) · Captions (one clip per cue) · Logo · Outro · Safe zone (off).
Audio: Voice (cleaned, -14 LUFS, inside the footage clip) · SFX transitions · SFX graphics. No music.
Run with system python from the repo root: python -X utf8 videos/0565/work/build_0565.py"""
import json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines, Timeline
import adjustment_clip_drt as ADJ

r, p, mp = connect("0565")
RN = os.path.join(REEL, "renders")
TEXT, CAPS, CUTV, SFXV, CIRV, BDV = "ed_text_v2.mov", "ed_caps_v1.mov", 1, 1, 1, 2
PLAN = json.load(open(os.path.join(HERE, "plan.json"))); PIECES = PLAN["pieces"]
END, OUTRO_AT, OUTRO_N = PLAN["end"], 1447, 167
NAME = "0565 Edit"
UNDER = ["Footage", "Cut FX", "B-roll A", "B-roll B", "Face circle", "Backdrop", "Magazine text", "Cutout", "Magazine text (front)"]      # under the grade (user brief: text + cut-out under the Adjustment Clip)
GRADE = "GRADE (Adjustment Clip: edit me)"
LOOK = {"NodeIndex": "1", "Slope": "1.0 1.0 1.0", "Offset": "-0.008 -0.008 -0.008", "Power": "1.04 1.04 1.04", "Saturation": "1.05"}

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
B = bin_(mp, "0565 build")
T = Timeline(p, mp, NAME)
tl, t0 = T.tl, T.t0
M = lambda path, b=B: media(mp, os.path.abspath(path), b)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))

# --- Footage + voice (V1 + A1 together, one clip per kept piece)
tf = T.track("video", "Footage"); T.track("audio", "Voice")
src = M(os.path.join(HERE, "IMG_0565_cfr30_v2.mov"), bin_(mp, "0565 footage"))
for q in PIECES:
    mp.AppendToTimeline([{"mediaPoolItem": src, "startFrame": q["src_in"], "endFrame": q["src_out"], "trackIndex": tf, "recordFrame": t0 + q["rec"]}])
sys.path.insert(0, HERE)
import make_zoomcut as MZ
ti = T.track("video", "Cut FX")
for a, b, vis in MZ.CLOSE:        # one clip per close stretch: push in through its first cut, hold, pull out through its last
    T.put(M(os.path.join(RN, "zoom", f"punch_{a}_v{MZ.VER}.mov")), 0, b + (MZ.POST if vis else 0) - (a - MZ.PRE), ti, a - MZ.PRE)

import make_broll as MB
trk = {"BA": T.track("video", "B-roll A"), "BB": T.track("video", "B-roll B")}; tfc = T.track("video", "Face circle")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, c[4] - c[3], trk[c[7]], c[3])
for n, a, b in MB.CIRCLES:
    T.put(M(os.path.join(RN, f"circle_{n}_v{CIRV}.mov")), 0, b - a - 6, tfc, a + 3)

G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))
tbd, tb, tc = T.track("video", "Backdrop"), T.track("video", "Magazine text"), T.track("video", "Cutout")
txt = M(os.path.join(RN, TEXT))
for key, (a, b) in G["stretch"].items():
    T.put(M(os.path.join(RN, f"backdrop_{key}_v{BDV}.mov")), 0, b - a, tbd, a)
    T.put(M(os.path.join(RN, f"cutout_{key}_v{CUTV}.mov")), 0, b - a, tc, a)
for a, b in G["pops"]:            # one clip per pop-up, so each can be moved or removed on its own
    T.put(txt, a, min(b, END) - a, tb, a)
import gen_ed as GE                # the closing line rides ABOVE the cut-out (his hand rises over it at ~1430)
T.put(M(os.path.join(RN, "ed_front_v2.mov")), 0, END - GE.FRONT_AT, T.track("video", "Magazine text (front)"), GE.FRONT_AT)

# --- the grade: ONLY on the Adjustment Clip
names = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
adj = tl.GetItemListInTrack("video", names[GRADE]) or []
print("adjustment clip:", [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in adj], "CDL set:", [x.SetCDL(LOOK) for x in adj] if NEW else "kept (the timeline existed: the user may have regraded)")

tg = T.track("video", "Film grain"); grain = M(os.path.join(RN, "cine_grain_120f_v1.mov"))
for a in range(0, END, 120):
    T.put(grain, 0, min(120, END - a), tg, a)
for it in tl.GetItemListInTrack("video", tg):
    it.SetProperty("CompositeMode", 6); it.SetProperty("Opacity", 55.0)        # 6 = Overlay: mid-grey is neutral

tcp = T.track("video", "Captions"); cap = M(os.path.join(RN, CAPS))
for a, b in G["caps"]:
    T.put(cap, a, b - a, tcp, a)
T.put(M(os.path.join(RN, f"logo_only_shadow_{END}f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, OUTRO_N, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", f"r0565_sfx_transitions_v{SFXV}.wav"), ("SFX graphics", f"r0565_sfx_graphics_v{SFXV}.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + OUTRO_N), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
r.GetProjectManager().SaveProject()
